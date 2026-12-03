# Homework 1: GPU Media Worker

## Creative Idea
I generated a series of 10 visual concept cards illustrating different STEM and AI engineering career pathways (such as Cloud Architect, Machine Learning Engineer, Robotics Developer, and Data Scientist). I chose this topic because visual storytelling makes technical career paths easier for students to explore, and I can reuse this exact theme in Homework 3 and my capstone project.

## Run Configuration & Answers
- **Question 1 (Creative Idea):** 10 visual concept illustrations for STEM and AI career pathways designed for student career exploration.
- **Question 2 (Model):** `Efficient-Large-Model/Sana_1600M_1024px_diffusers` (Sana 1.6B)
- **Question 3 (Modality):** Image
- **Question 4 (Execution Method):** Endpoint (called locally via Python)
- **Question 5 (GPU):** L40S (`1gpu-8vcpu-32gb`, preemptible)
- **Question 6 (Median Generation Time per Asset):** `[TBD after run]` seconds
- **Question 7 (Projected Cost per Asset at N = 1000):** `$[TBD after run]`

## Cost & Timing Breakdown (Lesson 05 Formula)
- **GPU Hourly Rate (`rate`):** `$0.74/hr` (`$0.0002056/s`) for preemptible NVIDIA L40S with Intel CPU per [Nebius Pricing](https://nebius.com/prices)
- **Startup Time (`t_start`):** `[TBD]` s
- **Model Load Time (`t_ready`):** `[TBD]` s
- **Fixed Overhead per Run (`F = rate × (t_start + t_ready)`):** `$[TBD]`
- **Generation Times for 10 Assets:** `[t1, t2, t3, t4, t5, t6, t7, t8, t9, t10]` s
- **Median Generation Time (`t_gen_median`):** `[TBD]` s
- **Marginal Cost per Asset (`c = rate × t_gen_median`):** `$[TBD]`
- **Projected Cost per Asset at `N = 1000` (`(F / 1000) + c`):** `$[TBD]`

## Commercial API Comparison & Breakeven
- **Commercial API Equivalent:** Fal.ai / Replicate Sana 1024px endpoint (`~$0.003` – `$0.005` per image)
- **Self-Host Breakeven Volume (`N_breakeven = F / (P_api - c)`):** `[TBD]` assets

