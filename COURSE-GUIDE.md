# Beginner's Step-by-Step Guide: Production AI Agents for Generative Media

Welcome! This guide explains what the **DataTalks.Club Production AI Agents for Generative Media** course is all about, how the technology works in plain English, what we have already set up, and the exact steps to finish and submit your work.

---

## 1. What Is This Course About? (The Big Picture)

Imagine you have a spreadsheet of **100 or 1,000 people** (like students, customers, or gift recipients), and you want to automatically create a **personalized media package** for each person—such as a custom illustration, a spoken voice greeting, and a short animated video.

* **Why not just use a website like ChatGPT or Midjourney manually?** Clicking buttons 1,000 times takes forever and costs too much.
* **What we build instead ("The Personalized Media Factory"):**
  1. **Input List (`CSV` / `JSONL`):** A simple table of records (for example: student name, grade, STEM topic, and career goal).
  2. **The Planner (LLM Agent):** Reads each row and automatically writes clear instructions (prompts) for the image, voice, and video models.
  3. **GPU Media Workers:** Open-source AI models running on rented cloud graphics cards (GPUs) generate the actual picture, audio, and video files.
  4. **The Quality Judge:** An automated check inspects every generated image. If a picture looks broken or has weird garbled text, the system automatically retries it.
  5. **Cost & Scale Tracking:** We measure how many seconds each step takes and calculate the exact **cost per generated file** (down to fractions of a cent).

---

## 2. How the 4 Course Modules Fit Together

| Module | Name | What You Do in Plain English |
| :--- | :--- | :--- |
| **Module 1** | **Make it work** | Rent a cloud GPU on Nebius, generate **10 media files in one run**, learn how to keep secrets/large models out of Docker containers, and calculate how much 1 file costs. |
| **Module 2** | **Make it intelligent** | Connect an AI agent planner and an automatic "quality judge" so the system retries bad images on its own. |
| **Module 3** | **Make it scale** | Run batch jobs across 100+ records in parallel and save all finished media files into cloud storage buckets. |
| **Module 4** | **Make it production-ready** | Add monitoring, logging, and cost alerts so you can prove your system is fast, reliable, and stays within budget. |

---

## 3. What We Have Already Completed (Setup Checklist)

Even before spending a single cent of GPU credits, we completed all of the foundational setup:

### A. Accounts & Free Credits
* **Course Portal (`courses.datatalks.club`):** Signed in with `experimentvvrs@gmail.com` and applied for the **Production AI Agents for Generative Media** cohort *(Status: Under daily review)*.
* **Nebius AI Cloud Credits:** Applied to the **Nebius AI Builder Program** for **\$25 in free cloud GPU credits** *(Status: Under review, up to 2 business days)*. We intentionally **skipped adding a credit card** so Nebius wouldn't charge a \$25 deposit.

### B. Local Computer Setup (macOS)
* Downloaded the official course files (`DataTalksClub/production-ai-agents-for-media-generation`) onto your computer.
* Installed **`uv`** (a fast Python package manager) safely without breaking macOS system Python:
  ```bash
  pip3 install --user --break-system-packages uv
  python3 -m uv sync --extra notebooks
  ```

### C. Your Public GitHub Submission Repository
DataTalks.Club grades homework by checking your own public GitHub repository. We created **`mailtovvrs/production-ai-agents-media-generation`** with this clean layout:

```text
production-ai-agents-media-generation/
├── README.md                  # Homepage overview
├── COURSE-GUIDE.md            # This step-by-step beginner reference guide
├── .gitignore                 # Protects your secret API keys (.env) from being uploaded
├── projects/
│   └── proposal-template.md   # Your 1-page Capstone Proposal (STEM & Career Micro-Lesson Factory)
└── 01-homework/
    ├── README.MD              # Your Module 1 cost & timing report (ready for your run numbers)
    └── worker.py              # Python script that creates 10 images in 1 run & calculates costs
```

---

## 4. Exact Next Steps When Your Nebius Promo Code Arrives

Follow these steps in order once you receive your **Nebius AI Cloud** approval email:

### Step 1: Redeem Your Free \$25 Credits
1. Open the **Nebius AI Cloud** email (check your Primary, Promotions, and Spam tabs).
2. Log into the **Nebius Console**, look at the left sidebar, and click **Manage → Billing**.
3. Click **Apply promo code** and paste your **AI Cloud** code (no credit card needed).
4. Click **Manage → Budgets** in the left sidebar and set a **\$20 alert** so you never run out of free credits by accident.

### Step 2: Start the "Sana" Image Model on a Cheap GPU
1. In the Nebius left sidebar, go to **Serverless AI → Endpoints**.
2. Click to deploy the 1-click **Sana** template on a **preemptible L40S GPU** (`$0.74/hour` — the cheapest and fastest option).
3. Watch the status until it becomes **RUNNING**, and write down two numbers from the logs/timestamps:
   * **`t_start`:** How many seconds the server took to start up.
   * **`t_ready`:** How many seconds the AI model took to load into memory.
4. Copy your **Endpoint URL** and **API Token**.

### Step 3: Run Your 10-Asset Script (`worker.py`)
1. On your computer inside the `01-homework/` folder, create a hidden file named `.env` (never upload this file to GitHub!) with your two keys:
   ```env
   NEBIUS_ENDPOINT_URL=https://paste-your-endpoint-url-here
   NEBIUS_API_TOKEN=paste-your-secret-token-here
   ```
2. Run the script in your terminal:
   ```bash
   python3 worker.py
   ```
3. Type in `t_start` and `t_ready` when prompted. The script will generate **10 STEM career illustrations** in one run, save them in an `outputs/` folder, and print your exact answers for **Question 6** (median seconds per image) and **Question 7** (cost per image at 1,000 images).

### Step 4: STOP & DELETE Your GPU Endpoint Immediately!
> **CRITICAL RULE:** Nebius charges you every minute an Endpoint is `RUNNING`, even if you aren't generating images!
1. Go right back to **Serverless AI → Endpoints** in Nebius.
2. Click **Stop / Delete** on your Sana endpoint.
3. Check **Manage → Billing → Usage** the next day to verify charges stopped at `$0.00/hr`.

### Step 5: Update GitHub & Submit Homework 1
1. Open **`01-homework/README.MD`** on your GitHub repository, click the pencil (Edit) icon, fill in the numbers printed by `worker.py`, and click **Commit changes**.
2. *(Optional)* Post one of your generated images on LinkedIn or X, mention what you learned, tag `@DataTalksClub` and `@Nebius`, and copy the post link for bonus points.
3. Go to the **Module 1 Homework Form**: `https://datatalks.club`
4. Fill in Questions 1–7, paste the link to your **`01-homework`** GitHub folder, and click **Submit** before **Monday, December 7, 2026 at 3:59 PM PST**.
