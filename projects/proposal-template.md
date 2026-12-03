# Capstone Proposal: Personalized STEM & Career Micro-Lesson Factory

## 1. Problem and User
- **Who is the user or audience?** High school students, parents, and academic counselors exploring STEM subjects and future career pathways.
- **What personalized media asset set does each run produce, and why does it matter?** For each student profile and topic record, the pipeline generates a cohesive micro-lesson bundle: a custom visual concept diagram/illustration (`1024x1024` PNG), a clear narrated audio explanation (`MP3`), and—for priority pathways—a short animated visual explainer (`MP4`). Turning dry text summaries into multimodal visual + audio lessons improves student engagement and comprehension at scale.

## 2. Input Records (`CSV` or `JSONL`)
- **Dataset source:** `data/student_pathways_100.csv` (100% synthetic student learning profiles and STEM topics; no real personal data).
- **Schema (`id` column + required fields):** `id`, `student_grade`, `subject_area`, `topic_title`, `career_goal`, `visual_style`.
- **Target batch size for the capstone:** 100 records for image + speech narration, with a deterministic 10-record sample (`seed=42`) escalated to video animation.

## 3. GPU Media Models (At Least Two Modalities)

| Role | Exact Model ID & Revision | Modality | Target GPU & Preset | Licence Link |
|---|---|---|---|---|
| `image` | `Efficient-Large-Model/Sana_1600M_1024px_diffusers` (`ac0da2ff...`) | Text-to-image (`1024x1024` PNG) | `gpu-l40s-a` (`1gpu-8vcpu-32gb`) | [Apache-2.0](https://huggingface.co) |
| `speech` | `hexgrad/Kokoro-82M` (`f3ff3571...`) | Text-to-speech (`MP3` narration) | `gpu-l40s-a` (`1gpu-8vcpu-32gb`) | [Apache-2.0](https://huggingface.co) |
| `video` | `Wan-AI/Wan2.2-TI2V-5B-Diffusers` (`b8fff731...`) | Image/Text-to-video (`832x480` MP4, 5 s) | `gpu-l40s-a` (`1gpu-8vcpu-32gb`) | [Apache-2.0](https://huggingface.co) |

## 4. Pipeline & Quality Checks
- **Brief → Planner (LLM) → GPU Tools → Judge/Checks → Object Storage:**
  1. **Planner (`llm`):** Converts each student topic record into structured JSON containing a 60-word narration script (`speech_text`), a clean visual scene description (`image_prompt`), and camera/subject motion instructions (`motion_prompt`).
  2. **Keyframe (`image`) + Judge:** Generates the `1024x1024` educational illustration via Sana and validates it against acceptance criteria before proceeding (up to 2 retries on failure).
  3. **Narration (`speech`):** Generates the spoken audio lesson via Kokoro-82M once the keyframe passes.
  4. **Animation (`video`, async Job):** Runs asynchronously as a batch GPU Job on the 10 sampled records whose keyframes passed quality checks, writing all final artifacts and metadata manifests to S3-compatible Object Storage.
- **Which step runs asynchronously (Job or ticketed video generation)?** Both the batch keyframe/speech shard runs and the 10-record `Wan2.2` video generation step execute asynchronously as serverless GPU Jobs writing outputs directly to Object Storage.
- **Two observable acceptance criteria the judge/check will enforce before accepting an asset:**
  1. **Subject & Concept Alignment:** The generated illustration clearly depicts the core STEM/career subject specified in `topic_title` without missing key visual elements.
  2. **Artifact & Text-Free Hygiene:** The image contains no garbled/unreadable pseudo-text, watermarks, or severe anatomical/structural distortions (since lesson labels are overlaid programmatically).

## 5. Initial Budget Estimate (Using the Lesson 1.5 Cost Model)
- **GPU hourly rate (`$/h`) and source link:** `$1.5484/h` (`rate = $0.0004301/s`) for `gpu-l40s-a` (`1gpu-8vcpu-32gb`, `eu-north1`) per [Nebius Compute Pricing](https://nebius.com).
- **Marginal cost per asset (`c = rate × t_gen`) for each model:**
  - `Sana` (image, `4.42 s`): `$0.0004301 × 4.42 = $0.0019` per image
  - `Kokoro-82M` (speech, `1.88 s`): `$0.0004301 × 1.88 = $0.0008` per audio clip
  - `Wan2.2-TI2V-5B` (video, `157.49 s`): `$0.0004301 × 157.49 = $0.0677` per 5s video
- **Fixed startup + load overhead (`F = rate × (t_start + t_ready)`) per worker run:**
  - `F_image`: `$0.1140` per worker run
  - `F_speech`: `$0.1042` per worker run
  - `F_video`: `$0.0004301 × 722.20 s = $0.3106` per worker run
- **Estimated total GPU cost for the capstone batch (100 image/speech records + 10 video records + ~20% retry allowance):**
  - **Images (120 generations incl. 20% retries across 2 shard Jobs):** `(2 × $0.1140) + (120 × $0.0019) = $0.2280 + $0.2281 = $0.4561`
  - **Speech (100 audio clips across 1 shard Job):** `(1 × $0.1042) + (100 × $0.0008) = $0.1042 + $0.0809 = $0.1851`
  - **Video (10 clips across 2 shard Jobs):** `(2 × $0.3106) + (10 × $0.0677) = $0.6212 + $0.6774 = $1.2986`
  - **Estimated Total GPU Compute:** **`~$1.94`** (comfortably within the `$5.00` capstone budget).

