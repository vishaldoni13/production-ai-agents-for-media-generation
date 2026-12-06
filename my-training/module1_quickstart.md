# Module 1 Quick-Start Checklist (HW1 Due Tomorrow: Mon 7 Dec 2026)

## 🚨 IMMEDIATE: Before You Do Anything Else

### 1. Nebius Account Status
- [ ] Do you already have a Nebius account + Builder credits?
- [ ] If YES → Skip to step 2
- [ ] If NO → Create account at: https://nebius.com
  - Redeem Builder promo code in Billing ($25 free on join)
  - Wait for credits to appear

### 2. M3 Quota Request (LONG LEAD TIME)
- [ ] Request ≥10 preemptible VMs/disks/allocations
- [ ] This has long lead time — do it TODAY
- [ ] Use: https://docs.nebius.com/serverless/pricing-quotas
- [ ] Target: gpu-l40s-a, 1gpu-8vcpu-32gb, preemptible

### 3. Create Sana Endpoint
```bash
# 1. Open console
https://console.nebius.com/serverless/endpoint/create?template=sana

# 2. Select: preemptible L40S (template default)
# 3. Generate token → COPY IT BEFORE CLICKING CREATE
# 4. Click Create → copy the HTTPS URL

# 5. Note the time you clicked Create → this is your --startup-s
```

### 4. Run HW1
```bash
# From repo root
cd my-homework/module1-gpu-media-worker

# Replace <X> with your startup seconds, <Y> with actual $/h price
uv run python run_homework1.py --mode endpoint \
  --startup-s <X> \
  --price-per-hour <Y> \
  --api-price <Z>  # optional: closest per-call API price
```

**Expected output:**
- `runs/<timestamp>/scene-01.png … scene-10.png`
- `metrics.json` (all latencies + SHA256)
- `answers_summary.md` (Q2–Q7 filled)

### 5. Critical: STOP the Endpoint
- [ ] In Nebius console, open the Endpoint → click **Stop** (not Delete)
- [ ] OR click **Delete** if you're done forever
- [ ] **This is part of the homework** — an idle RUNNING Endpoint bills every second

### 6. Check Billing → Usage
- [ ] Confirm nothing is still billing the next day
- [ ] If something is billing → stop it immediately

### 7. Fill submission_draft.md
Copy from your `answers_summary.md`:
- Q1: "Leo's ten little journeys" description
- Q2: Sana model + revision hash `ac0da2ff55fbe434795be0dce883042e4d49e2fc`
- Q3: Image
- Q4: Endpoint
- Q5: L40S
- Q6: Median generation time from metrics.json
- Q7: Projected cost per asset at N=1000
- Breakeven vs API: assets count + API price source + date

### 8. Submit
- [ ] Submit at: https://courses.datatalks.club/production-ai-agents-generative-media/homework/module1
- [ ] File: values from `metrics.json` / `answers_summary.md` — never invent measurements

### 9. Learning-in-Public Post
- [ ] Draft at: `my-homework/module1-gpu-media-worker/submission_draft.md` lines 26-38
- [ ] Include generated image, median time, cost per asset at 1000
- [ ] Tag: @DataTalksClub @Nebius

---

## 📋 Key Commands Reference

### Self-Test (No GPU needed)
```bash
python3 run_homework1.py --self-test
```

### Cost Math Formulas (you'll use these in Q7/Q8)
```
rate = price_per_hour / 3600.0
t_gen = median(latencies)
marginal = rate * t_gen
fixed = rate * (startup_s + ready_s + load_s)
cost_per_asset_at_N = fixed / N + marginal
breakeven = ceil(fixed / (api_price - marginal))   if api_price > marginal
```

### HW1 Script Arguments
| Argument | Description |
|---|---|
| `--mode endpoint` | Call Nebius Endpoint from laptop (recommended) |
| `--mode local` | Load Sana on local CUDA GPU (DevLab) |
| `--count 10` | Generate 10 assets (homework requirement) |
| `--price-per-hour <X>` | USD/hour your run actually paid (REQUIRED for Q7) |
| `--api-price <X>` | Per-asset USD price of closest per-call API (optional) |
| `--startup-s <X>` | Seconds from Create-click to RUNNING |

### Important Files
- `my-homework/module1-gpu-media-worker/prompts.json` — your 10 scenes
- `my-homework/module1-gpu-media-worker/prompts.json` — your 10 scenes
- `my-homework/module1-gpu-media-worker/run_homework1.py` — the run script
- `my-homework/module1-gpu-media-worker/metrics.json` — output latencies
- `my-homework/module1-gpu-media-worker/answers_summary.md` — Q2–Q7 answers (SUBMIT THIS)
- `my-homework/module1-gpu-media-worker/submission_draft.md` — submission draft with learning-in-public post

---

## ⏰ Timeline Reminder

| Milestone | Date | Status |
|---|---|---|
| **HW1 due** | Mon 7 Dec 2026 (TOMORROW) | 🔴 **START NOW** |
| HW2 due | 14 Dec 2026 | — |
| HW3 due | 21 Dec 2026 | — |
| Capstone Attempt 1 | Fri 15 Jan 2027 23:59:59 UTC | — |
| Capstone Attempt 2 (safety) | 29 Jan 2027 | — |

---

## 💡 Pro Tips

1. **First request is slowest** (~5.5 s for Sana to download + load). Subsequent ones are ~1.2 s.
2. **Same prompt + same seed = same image** (reproducibility), but seed 7 gives a new image if the prompt changes.
3. **Preemptible means:** Nebius can take the GPU back at any time. If it happens, your Job ends in ERROR and you must re-run (paying startup + model load again).
4. **Stop the Endpoint immediately** after each run. An idle RUNNING Endpoint is the #1 way people accidentally overspend.
5. **Record the API price honestly** for Q7/breakeven. If you can't find an equivalent, say so — honest answers count.

---
*Quick-start generated as part of my-training module 1. Keep this checklist handy as you complete HW1.*