import base64
import os
import statistics
import time
from pathlib import Path
import requests
from dotenv import load_dotenv

load_dotenv()

ENDPOINT_URL = os.environ["NEBIUS_ENDPOINT_URL"].rstrip("/")
API_TOKEN = os.environ["NEBIUS_API_TOKEN"]
GPU_HOURLY_RATE = 0.74  # Preemptible NVIDIA L40S ($/hr)

PROMPTS = [
    "Clean modern flat vector illustration of a Cloud Architect designing glowing server nodes in the sky, vibrant teal and navy palette, no text",
    "Clean modern flat vector illustration of a Machine Learning Engineer training neural network crystals on a holographic screen, no text",
    "Clean modern flat vector illustration of a Robotics Developer assembling a friendly articulated robotic arm in a bright lab, no text",
    "Clean modern flat vector illustration of a Data Scientist uncovering glowing geometric patterns inside a data prism, no text",
    "Clean modern flat vector illustration of a Cybersecurity Specialist shielding a digital city with a luminous hexagonal barrier, no text",
    "Clean modern flat vector illustration of a Biomedical Engineer examining a glowing 3D DNA helix hologram, no text",
    "Clean modern flat vector illustration of an Aerospace Engineer testing a sleek reusable rocket model in a wind tunnel, no text",
    "Clean modern flat vector illustration of a Renewable Energy Engineer monitoring solar arrays and wind turbines at sunrise, no text",
    "Clean modern flat vector illustration of a Computer Vision Engineer teaching a smart camera to recognize wildlife in nature, no text",
    "Clean modern flat vector illustration of a Quantum Computing Researcher calibrating a golden dilution refrigerator chandelier, no text",
]


def main() -> None:
    out_dir = Path("outputs")
    out_dir.mkdir(exist_ok=True)

    headers = {
        "Authorization": f"Bearer {API_TOKEN}",
        "Content-Type": "application/json",
    }

    # Record startup + readiness time from your Nebius Endpoint logs (in seconds)
    t_start = float(input("Enter Endpoint startup time t_start (seconds): "))
    t_ready = float(input("Enter Model load time t_ready (seconds): "))

    gen_times = []
    for idx, prompt in enumerate(PROMPTS, start=1):
        t0 = time.perf_counter()
        resp = requests.post(
            f"{ENDPOINT_URL}/v1/images/generations",
            headers=headers,
            json={
                "model": "Efficient-Large-Model/Sana_1600M_1024px_diffusers",
                "prompt": prompt,
                "width": 1024,
                "height": 1024,
                "num_inference_steps": 18,
                "seed": 42 + idx,
                "response_format": "b64_json",
            },
            timeout=120,
        )
        resp.raise_for_status()
        elapsed = time.perf_counter() - t0
        gen_times.append(elapsed)

        img_b64 = resp.json()["data"][0]["b64_json"]
        (out_dir / f"career_{idx:02d}.png").write_bytes(base64.b64decode(img_b64))
        print(f"[{idx}/10] Saved career_{idx:02d}.png in {elapsed:.2f}s")

    rate_per_sec = GPU_HOURLY_RATE / 3600.0
    fixed_cost = rate_per_sec * (t_start + t_ready)
    median_gen = statistics.median(gen_times)
    marginal_cost = rate_per_sec * median_gen
    projected_1000 = (fixed_cost / 1000.0) + marginal_cost

    print("\n--- Homework 1 Summary ---")
    print(f"Generation times (s): {[round(t, 2) for t in gen_times]}")
    print(f"Q6 Median generation time: {median_gen:.2f} s")
    print(f"Fixed overhead (F): ${fixed_cost:.4f}")
    print(f"Marginal cost per asset (c): ${marginal_cost:.5f}")
    print(f"Q7 Projected cost per asset at N=1000: ${projected_1000:.5f}")


if __name__ == "__main__":
    main()

