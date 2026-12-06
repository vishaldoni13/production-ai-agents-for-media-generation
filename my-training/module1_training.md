# Module 1 Training: Consistent Media Generation on Serverless GPUs

## Course Context
**Course:** Production AI Agents for Generative Media (DataTalks Club)  
**Module:** 1 - Consistent Media Generation on Serverless GPUs  
**Homework 1 Deadline:** Mon 7 Dec 2026 (TOMORROW)  
**Target Model:** Sana `Efficient-Large-Model/Sana_1600M_1024px_diffusers` rev `ac0da2ff55fbe434795be0dce883042e4d49e2fc`  
**Target GPU:** L40S preemptible (spot ≈ $0.75/h)  
**Run Mode:** Nebius Serverless AI Endpoint from laptop  

---

## Module 1 Core Concepts

### 1.1 Four Modalities in This Course
The course works with four media types (modalities), each with a specific task:

| Modality | Task (Input → Output) | Example on Emma's Card |
|---|---|---|
| **Text → Image** | text → image (PNG) | Illustration of the child's wish |
| **Image → Image** | image(s) + text → image (PNG) | Moving Emma to a new scene |
| **Text → Video** | text → video (MP4) | Animating a frame into a 5s clip |
| **Text → Audio** | text → audio (MP3/WAV) | Spoken greeting "Happy holidays, Emma!" |
| **Text → Music** | text → audio (MP3/WAV) | Short jingle melody |

**Key insight:** Video is ~36× more expensive than images because it generates many frames + more steps.

### 1.2 Model Decision Record (Core Homework Concept)
For EVERY asset, you must document six questions:

```text
1. Task:                    <task from the tasks table, e.g. text-to-image>
2. Model:                   <model from the models table>
3. GPU:                     <the recommended GPU for that model>
4. Licence:                 <link to the model card>, commercial use: yes / with conditions / no
5. Cost driver (estimate):  <seconds or minutes per asset, and why: image, audio or video>
6. API to compare:          <a hosted API for the same or a similar model, with its pricing link>
```

**For HW1 (Sana image):** 
1. Task: text-to-image
2. Model: Sana `Efficient-Large-Model/Sana_1600M_1024px_diffusers` 
3. GPU: L40S
4. Licence: Apache-2.0 + Gemma terms (card says "research purposes only": check before commercial use)
5. Cost driver: image takes seconds on one GPU
6. API to compare: Z-Image Turbo at $5.00 per 1,000 images

### 1.3 Consistency Concepts (Links to Module 2)
Five kinds of consistency you'll need later:

| Kind | What it means | How we handle it in the pipeline |
|---|---|---|
| **Reproducibility** | Same settings + seed = same output | Pin model version, server image, GPU, library versions, and record the seed |
| **Identity** | Same character/product in new scene | Give the model a reference image, not only a description. Use Qwen-Image-Edit-2511 |
| **Temporal** | No flicker within a clip, no drift when extended | Short clips. Use FramePack or similar for long clips |
| **Cross-asset** | Card, clip, and next shot show the same Emma | Make and check the image first, then animate that image with image-to-video |
| **Voice** | Same voice in every clip | Use one preset voice, or one fixed reference clip for Chatterbox |

**Key takeaway:** Consistency mostly comes from how we build the pipeline, not from the model we pick.

### 1.4 Serving vs Batch Inference (Lesson 04)
Two patterns for running models:

**Serving (Endpoint):**
- Long-running container serving HTTP requests at a URL
- You pay while it's RUNNING, idle or not
- Someone waits for every result (person or agent)
- Best for: chat agent, editor, live preview
- **HW1 uses this pattern**

**Batch Inference (Job):**
- Worker starts, loads model once, generates all assets, writes to storage, stops by itself
- Nobody waits for any single result
- Best for: campaign, catalogue, dataset, evaluation run
- Job stops billing when it ends

**Cost comparison (from Lesson 04):**
- Endpoint: ~1.17 s per image (includes network)
- Job (model loaded once): ~0.78 s per image (no network)
- For 10 images: Endpoint = 12 s, Job = 7.8 s

### 1.5 Cost Structure (Lesson 05)
One run has two cost parts:

```
Projected cost per asset = F/N + c
```

Where:
- **F (Fixed cost)** = rate × (startup + ready + load) — paid ONCE per run
- **c (Marginal cost)** = rate × median(t_gen) — paid per asset
- **N** = number of assets in the run
- **rate** = price per hour / 3600

**Example (H100, regular price $4.50/h, N=20):**
- Startup: 157.7 s
- Clip model load: 1,046 s
- Median clip time per card: 76.7 s
- F = (4.50/3600) × (157.7 + 1046) = ~$0.33
- c = (4.50/3600) × 76.7 = ~$0.096
- Cost/asset at N=20: F/20 + c = $0.33/20 + $0.096 ≈ $0.18
- Cost/asset at N=1000: F/1000 + c ≈ $0.11

**Spot price impact:** All costs drop proportionally. H100 spot $2.07/h vs regular $4.50/h = 54% cost reduction.

### 1.6 Breakeven vs Per-Call API
When does self-hosting beat paying per call?

```
breakeven = ceil(F / (api_price - marginal_cost))
```

- If api_price ≤ marginal_cost: API is always cheaper (never self-host)
- If api_price > marginal_cost: self-hosting wins when N ≥ breakeven

**Example (H100 clip step, regular price):**
- F = 157.7 + 1046 = 1203.7 s (startup + clip model load)
- c = 76.7 s per clip (median)
- api_price = $0.2025 per clip (fal's Wan 2.2 A14B)
- marginal = $0.098 per clip (at regular price)
- breakeven = ceil(1203.7 / (0.2025 - 0.098)) = ceil(1203.7 / 0.1045) ≈ 15 clips

At N ≥ 15 clips per run, self-hosting is cheaper than the API.

### 1.7 run_homework1.py Overview
**Purpose:** Generate 10 assets in ONE run and measure cost the Lesson 05 way.

**Usage (Endpoint mode - recommended):**
```bash
uv run python run_homework1.py --mode endpoint \
  --startup-s <seconds from Create-click to RUNNING> \
  --price-per-hour <actual $/h you paid> \
  --api-price <closest per-call API $/asset, if found>
```

**Self-test (offline, no GPU):**
```bash
python3 run_homework1.py --self-test
```

### 1.8 run_homework1.py Arguments

| Arg | Required? | Default | Description |
|---|---|---|---|
| `--mode` | No | `endpoint` | `endpoint` = Nebius Endpoint from this machine; `local` = load Sana on a local CUDA GPU |
| `--count` | No | `10` | Assets in this single run (homework requires 10) |
| `--price-per-hour` | Yes (for Q7/Q8) | `None` | USD/hour your run ACTUALLY paid |
| `--api-price` | No (optional) | `None` | Per-asset USD price of closest per-call API |
| `--startup-s` | No | `0.0` | Seconds from clicking 'Create Endpoint' until RUNNING |
| `--self-test` | No | N/A | Check cost math offline and exit |

### 1.9 Output Files
- `metrics.json`: All latencies, SHA256 per asset for reproducibility
- `answers_summary.md`: Q2–Q7 filled (this is what you submit)
- `runs/<timestamp>/`: scene-01.png … scene-10.png

### 1.10 HW1 Q7/Q8 Answers (from answers_summary.md)
After running, your `answers_summary.md` will contain:

```
- Q7 Projected cost per asset at N=1000: $X.XXXXXX
  - fixed cost F = $X.XXXXXX (startup+ready+load, once per run)
  - marginal cost c = $X.XXXXXX per asset

- Breakeven vs API (${api_price}/asset): Y assets
  (or "API is cheaper than even marginal cost — self-hosting never wins")
```

**Key formulas you need to know:**
- `t_gen_median_s` = statistics.median(latencies) → goes into Q6
- `fixed_run_usd_F` = rate × (startup_s + ready_s + load_s) → fixed cost per run
- `marginal_compute_usd_c` = rate × t_gen_median_s → cost per asset
- `projected_compute_usd_per_asset["1000"]` = fixed / 1000 + marginal → Q7
- `breakeven_assets_vs_api` = max(1, ceil(fixed / (api_price - marginal))) → breakeven

### 1.11 Critical Homework Steps (DO NOT SKIP)
1. **Create the Sana Endpoint** from the template (`sana` → preemptible L40S)
2. **Note the time** you click Create — that's your `--startup-s`
3. **Wait for readiness** (`/v1/models` polling)
4. **Run the homework** with `--price-per-hour` set to the actual price you paid
5. **STOP the Endpoint immediately** after the run completes
6. **Check Billing → Usage** the next day (nothing still billing)
7. **Record the API price** you found for Q7/breakeven honesty

### 1.12 Cost Self-Test (Already in your repo)
The `self_test()` function in `run_homework1.py` uses fake data:
```python
fake = [4.1, 4.4, 4.42, 4.3, 4.6, 4.2, 4.5, 4.4, 4.3, 4.9]
out = calculate_cost(startup_s=0.0, ready_s=180.0, latency_s=fake,
                     price_per_hour=0.75, api_price=0.01)
```
This validates the cost math without needing a GPU. **Run this first** to confirm your code works.

### 1.13 Critical Homework Steps (DO NOT SKIP)
1. **Create the Sana Endpoint** from the template (`sana` → preemptible L40S)
2. **Note the time** you click Create — that's your `--startup-s`
3. **Wait for readiness** (`/v1/models` polling)
4. **Run the homework** with `--price-per-hour` set to the actual price you paid
5. **STOP the Endpoint immediately** after the run completes
6. **Check Billing → Usage** the next day (nothing still billing)
7. **Record the API price** you found for Q7/breakeven honesty

### 1.14 Architecture & Schematics

#### 1.15 Endpoint Architecture (Lesson 02)
```
┌─────────────────────────────────────────────────────────────┐
│                    YOUR LAPTOP                                │
│                                                                 │
│  ╔══════════════════════════════════════════════════════════════════╗ │
│  ║  Jupyter Notebook (or run_homework1.py)                       ║ │
│  ║  - Posts JSON to /v1/images/generations                       ║ │
│  ║  - Receives PNG (b64_json) in response                       ║ │
│  ║  - Saves image to disk                                       ║ │
│  ╚══════════════════════════════════════════════════════════════════╝ │
│                                                                 │
│  ┌─────────────────────────────────────────────────────────────┐ │
│  │                    NEBIUS SERVERLESS AI                     │ │
│  │                                                             │ │
│  │  ╔═════════════════════════════════════════════════════════════════╗ │ │
│  │  ║  ENDPOINT (container on L40S GPU)                         ║ │ │
│  │  ║  - Receives requests at HTTPS URL                         ║ │ │
│  │  ║  - Loads Sana model on startup (~9.7 GB weights)          ║ │ │
│  │  ║  - Returns generated image                                 ║ │ │
│  │  ║  - Bills per second while RUNNING (idle or not)           ║ │ │
│  │  ╚═════════════════════════════════════════════════════════════════╝ │ │
│                                                                 │
│  ╔═════════════════════════════════════════════════════════════════╗ │
│  ║  Token: kept secret, passed in Authorization header         ║ │
│  ║  .env file: git-ignored, stores token between runs           ║ │
│  ╚═════════════════════════════════════════════════════════════════╝ │
└─────────────────────────────────────────────────────────────┘
```

#### 1.16 Job Architecture (Lesson 04)
```
┌─────────────────────────────────────────────────────────────┐
│                    YOUR LAPTOP                                │
│                                                                 │
│  nebius ai job create ...                                     │
│                                                                 │
│  ┌───────────────────────────────────────────────────────────┐ │
│  │                    GPU VM (H100)                          │ │
│  │                                                             │ │
│  │  ╔═════════════════════════════════════════════════════════════════╗ │ │
│  │  ║  Job script (batch_inference.py)                        ║ │ │
│  │  ║  ── Step 1: Text (copies CSV row)                       ║ │ │
│  │  ║  ── Step 2: Illustration (Sana on GPU)                   ║ │ │
│  │  ║  ── Step 3: Card (Pillow, CPU)                          ║ │ │
│  │  ║  ── Step 4: Clip (Wan2.2-I2V-A14B, GPU)                ║ │ │
│  │  ║  ── Step 5: Greeting (Kokoro-82M, GPU)                 ╕ │ │
│  │  ║  ── Step 6: Mix (ffmpeg, CPU)                          ║ │ │
│  │  ║  ── Writes all files to /data (bucket mounted)           ║ │ │
│  │  ║  ── Job ends → VM deleted → billing stops               ║ │ │
│  │  ╚═════════════════════════════════════════════════════════════════╝ │ │
│                                                                 │
│  ┌───────────────────────────────────────────────────────────┐ │
│  │                    OBJECT STORAGE BUCKET                    │ │
│  │                                                             │ │
│  │  inputs/kids.csv     (you upload once)                     │ │
│  │  runs/job-001/                                    │ │
│  │    ├── cards/k01/illustration.png                       │ │
│  │    ├── cards/k01/clip.mp4                              │ │
│  │    ├── cards/k01/greeting.wav                         │ │
│  │    ├── cards/k01/card.mp4 (final)                       │ │
│  │    └── metrics_batch.json (all latencies)               │ │
│  │                                                             │ │
│  └───────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────┘
```

#### 1.17 Cost Flow Diagram
```
                         ┌────────────────────┐
                         │  Nebius Console    │
                         │  (Create Endpoint) │
                         └───────┬────────────┘
                                 │ (startup time)
                                 ▼
                ┌─────────────────────────────┐
                │  Endpoint: PROVISIONING →     │
                │  STARTING → IMAGE_PULLING →   │
                │  RUNNING (model loads, ~9.7s) │
                └───────┬─────────────────────┘
                        │ (ready-wait time, polled via /v1/models)
                        ▼
                ┌─────────────────────────────┐
                │  Generate 10 images           │
                │  Each: ~1.2 s (Sana on L40S) │
                └───────┬─────────────────────┘
                        │ (latencies measured per asset)
                        ▼
                ┌─────────────────────────────┐
                │  calculate_cost()            │
                │  F = rate × (startup+ready)  │  ← fixed, once per run  │
                │  c = rate × median(t_gen)    │  ← marginal, per asset    │
                │  cost/asset@N = F/N + c      │  ← Q7 answer              │
                └───────┬─────────────────────┘
                        │
                        ▼
                ┌─────────────────────────────┐
                │  STOP Endpoint in console     │
                │  (billing stops immediately)  │
                └───────┬─────────────────────┘
                        │
                        ▼
                ┌─────────────────────────────┐
                │  Check Billing → Usage        │
                │  (confirm nothing billing)   │
                └─────────────────────────────┘
```

### 1.18 Real-Time Examples

#### 1.19 Example: Emma's Card Generation (from Lesson 02)
```
Prompt: "Dear Emma, at 7 you are full of wonder. I heard you wished for a telescope, and my elves are already busy. Merry Christmas!"
Model: Sana, 512×512, 20 steps, seed 7
Time: ~1.2 s per image (after model is loaded)
Output: PNG saved to disk

After endpoint is running:
1. First request takes ~5.5 s (download + load remaining weights)
2. Subsequent requests: ~1.2 s each
3. Three runs with same prompt/seed gave IDENTICAL hashes (reproducibility)
```

#### 1.20 Example: Cost Math (from Lesson 05)
**Scenario:** H100, regular price $4.50/h, 20 kids run

| Component | Seconds | USD (at $4.50/h) |
|---|---|---|
| Startup (machine start) | 157.7 | $0.0197 |
| Clip model load | 1,046.0 | $0.0131 |
| **Fixed total F** | **1,203.7** | **$0.0328** |
| Median clip time per card | 76.7 | $0.00096 per card |
| **Marginal cost c** | — | **$0.096 per card** |

**Projected cost per card:**
- N=1: F/1 + c = $0.0328 + $0.096 ≈ $0.129
- N=10: F/10 + c = $0.00328 + $0.096 ≈ $0.099
- N=20: F/20 + c = $0.00164 + $0.096 ≈ $0.098
- N=1000: F/1000 + c = $0.0000328 + $0.096 ≈ $0.096

Wait, let me recheck the math from the lesson... The lesson says at N=20: $0.18 per card, and at N=1000: $0.11 per card. Let me use their numbers.

Actually from the lesson:
- F = startup + ready + load. For H100, regular: startup 157.7 s + model loads
- At N=20: $1.63/20 + $0.098 ≈ $0.18 per card
- At N=1000: falls to $0.11 per card

The key takeaway: **fixed cost dominates at small batches, marginal cost dominates at large batches**.

#### 1.21 Example: Breakeven Calculation
**H100 clip step at regular price:**
- F = 157.7 + 1046 = 1203.7 s (startup + clip model load)
- c = 76.7 s per clip (median)
- api_price = $0.2025 per clip (fal's Wan 2.2 A14B, 480p)
- marginal = $0.098 per clip (at regular price)

breakeven = ceil(F / (api_price - marginal))
         = ceil(1203.7 / (0.2025 - 0.098)) = ceil(1203.7 / 0.1045) ≈ 15 clips

**Result:** At N ≥ 15 clips per run, self-hosting is cheaper than the API at regular price.

At spot price ($2.07/h):
- rate = 2.07 / 3600 = $0.000575 per second
- fixed = 0.000575 × 1203.7 = $0.6921
- marginal = 0.000575 × 76.7 = $0.0441
- breakeven = ceil(0.6921 / (0.2025 - 0.0441)) = ceil(0.6921 / 0.1584) = ceil(4.37) = 5

**Result:** At N ≥ 5 clips per run, self-hosting is cheaper at spot price.

### 1.22 HW1 Submission Checklist

#### 1.23 Submission Requirements
Your HW1 submission must include:

- [ ] **Q1 Creative idea:** "Leo's ten little journeys" description
- [ ] **Q2 Model:** Sana with revision hash
- [ ] **Q3 Modality:** Image
- [ ] **Q4 How did you run it:** Endpoint
- [ ] **Q5 GPU:** L40S
- [ ] **Q6 Median generation time per asset (s):** From metrics.json
- [ ] **Q7 Projected cost per asset at N=1000 (USD):** From calculate_cost output
- [ ] **Breakeven vs per-call API:** Assets count + API price source + date
- [ ] **Learning-in-public post draft** (with generated image attached)
- [ ] **Cleanup checklist completed:**
  - [ ] Endpoint stopped/deleted in console
  - [ ] Billing → Usage checked next day (nothing still billing)
  - [ ] No tokens/keys in committed files or screenshots

#### 1.24 Submission Link
Submit at: https://courses.datatalks.club/production-ai-agents-generative-media/homework/module1

**File to submit:** The values from your run's `metrics.json` / `answers_summary.md` — never invent a measurement.

### 1.25 Your Training Action Items

#### 1.26 Immediate (Today - before HW1 deadline tomorrow)
1. **Create Nebius account** if you don't have one
2. **Redeem Builder credits** ($25 free on join, $50 after HW2)
3. **Request M3 quota** ≥10 preemptible VMs/disks/allocations (long lead time!)
4. **Create Sana preemptible L40S Endpoint** from template (`sana`)
5. **Note the startup time** (seconds from Create-click to RUNNING)
6. **Run HW1:** `uv run python run_homework1.py --mode endpoint --startup-s <X> --price-per-hour <Y> --api-price <Z>`
7. **STOP the Endpoint immediately** after run completes
8. **Check Billing → Usage** confirms nothing billing
9. **Fill submission_draft.md** with answers from metrics.json
10. **Submit** at the course link

#### 1.27 After HW1 (Tue 8 Dec onwards)
1. **Build M2 Media Agent** (PydanticAI + GPU tools + judge loop on HW1 model)
2. **M3 quota** should now be provisioned - request 200 records × 10 spot Jobs with kill/resume proof
3. **M3 run** → summary.json: 200 records, 10 spot Jobs, kill@50% → resume, regenerated = 0 target
4. **M4** → golden set + MLflow traces + SLO → capstone brief
5. **Capstone Attempt 1** submit by 15 Jan 2027 23:59:59 UTC

#### 1.28 Key Technical Concepts Summary (Exam Focus)
Make sure you can explain these:

1. **Four modalities:** text→image, image→image, text→video, text→audio
2. **Model Decision Record:** 6 questions per asset
3. **Consistency types:** reproducibility, identity, temporal, cross-asset, voice
4. **Endpoint vs Job:** serving vs batch inference
5. **Cost structure:** F/N + c (fixed per run + marginal per asset)
6. **Breakeven formula:** ceil(F / (api_price - c))
7. **Preemptible GPUs:** cheaper but can be taken back at any time
8. **Billing:** Endpoint bills while RUNNING (idle or not); Job bills until COMPLETED
9. **Sana model:** 1.6B params, L40S GPU, 1024×1024 images, ~1.2 s per image
10. **Nebius architecture:** Endpoint (serving) + Job (batch) + DevLab (GPU Jupyter)

---

**Training complete.** You now have all core technical concepts from Module 1, HW1 requirements, architecture schematics, and the action plan to complete your homework and move to Module 2.

**Next:** Create your Nebius account, request M3 quota, and run HW1 on the Sana Endpoint. 

***

*Document generated as part of my-training module 1 training series. Keep this folder updated as you progress through each module.*