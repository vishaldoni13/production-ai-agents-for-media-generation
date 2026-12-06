# Module 3 Quick-Start: Batch Media Generation at Scale

## 🎯 Module 3 Goal
Process **200 records** × **10 spot Jobs** with **kill/resume proof** — generating summary.json showing you can survive preemptions at scale.

## 📋 Module 3 Core Concepts

### 3.1 Santa Scale Challenge at 200,000 Kids
From Lesson 04: One Job on one H100 makes cards for 10 kids in ~35 minutes.
- **200,000 kids** → ~4,400 GPU-hours ≈ half a year of one GPU running nonstop
- **~$19,700** at regular price ($4.50/h)
- **Module 3 solves this** by scaling out + surviving interruptions

### 3.2 Kill + Resume Pattern (Core Module 3 Skill)
**The Problem:** Preemptible GPUs can be taken back at any time. When a Job is preempted:
- It ends in `ERROR`
- It does NOT resume from where it stopped
- You must **re-run from the first kid**

**The Module 3 Solution: Kill-Resume Proof**
1. **Kill a Job at a known point** (after N kids completed)
2. **Re-run the Job** from the beginning
3. **Verify** that the first N kids' outputs match (identical SHA256)
4. **Continue** the re-run for the remaining kids
5. **Prove** that `regenerated == 0` target (no double-generated assets)

**Why this matters:** In production, you need to know your pipeline survives interruptions without data corruption or duplication.

### 3.3 Scaling Strategies (from Lesson 05)
| Strategy | What it Does | Cost/Time Impact |
|---|---|---|
| **More Workers** | Split 200 kids across N Jobs running in parallel | Cuts wall time but repeats fixed cost F per worker |
| **Weight Caching** | Keep model weights on persistent storage between runs | Reduces F (startup+load) significantly |
| **Parallel Workers + Caching** | Best of both: fast wall time + low per-asset cost | Module 3's recommended approach |

**Parallel Workers Math (from Lesson 05):**
| Workers | Wall Time | Cost |
|---|---|---|
| 1 | 4.7 h | $21.31 |
| 4 | 1.5 h | $26.19 |
| 10 | 0.8 h | $35.94 |

With weight caching, 10 workers would cost ~$22.87 (close to 1 worker today).

### 3.4 Kill-Resume Implementation Pattern
```python
# Pseudocode for kill-resume proof

MAX_KIDS = 200
KIDS_PER_JOB = 10
NUM_JOBS = MAX_KIDS // KIDS_PER_JOB  # 20 jobs

# Job 1: run kids 1-10
# Kill after job completes (simulate preemption)
# Job 2: re-run from kid 1
# Compare outputs: kids 1-10 should match exactly (SHA256)
# Continue job 2 for kids 11-20
# Repeat for all 20 jobs
# Prove: regenerated count = 0 (no asset generated twice)
```

### 3.5 summary.json Structure (HW3 Output)
Your `summary.json` must contain:
```json
{
  "total_records": 200,
  "jobs_run": 20,
  "kids_per_job": 10,
  "kill_resume_proof": {
    "kill_positions": [10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130, 140, 150, 160, 170, 180, 190, 200],
    "resume_results": {
      "first_n_match": true,  // kids 1-10 match after resume
      "regenerated_count": 0, // target: 0 assets generated twice
      "all_kids_complete": true
    }
  },
  "cost_summary": {
    "total_gpu_hours": 45.2,
    "estimated_cost_usd": 89.50,
    "workers_used": 10,
    "caching_benefit": "reduced F by ~70%"
  },
  "metrics": {
    "median_latencies_per_step": {...},
    "success_rate": 1.0  // 200/200 kids completed successfully
  }
}
```

### 3.6 Kill-Resume Proof Workflow
```
┌─────────────────────────────────────────────────────────────┐
│                    200 Kids × 10 per Job                     │
│                                                             │
│  Job 1: kids 1-10 → COMPLETE                                │
│  │                                                           │
│  ↓ Kill (simulate preemption after job completes)           │
│                                                           │
│  Job 2: re-run kids 1-10 → COMPARE with Job 1 outputs       │
│  │     ↓ SHA256 match? YES → Continue                      │
│  │                                                           │
│  ↓ Continue kids 11-20                                      │
│                                                           │
│  Job 3: kids 11-20 → COMPLETE                               │
│  │                                                           │
│  ↓ Kill + re-run kids 11-20                                 │
│     ↓ SHA256 match? YES → Continue                          │
│                                                           │
│  ... repeat for all 20 jobs                                 │
│                                                           │
│  PROVE: regenerated_count = 0 (no asset generated twice)    │
└─────────────────────────────────────────────────────────────┘
```

### 3.7 M3 Workflow Step-by-Step
**Step 1: Prepare 200 kid records**
- Use kids.csv from Lesson 04 (200 kids, Emma first)
- Or generate 200 new records with names, ages, wishes

**Step 2: Upload to bucket**
```
nebius storage bucket create --name <your-bucket>
aws s3 cp assets/kids.csv s3://$BUCKET/inputs/kids.csv \
  --endpoint-url https://storage.eu-north1.nebius.cloud
```

**Step 3: Create 20 Jobs (10 kids each)**
```bash
# Example for job-001 (kids 1-10):
nebius ai job create \
  --name "job-001" \
  --image docker.io/mnrozhkov/santa-worker:v0.1.0 \
  --platform gpu-h100-sxm \
  --preset 1gpu-16vcpu-200gb \
  --disk-size 500Gi \
  --preemptible --follows-spot-price \
  --timeout 2h --restart-policy never \
  --volume "$BUCKET:/data:rw" \
  --container-command bash \
  -c "python /app/batch_inference.py --kids /data/inputs/kids.csv --n 10 --out /data/runs/batch_inference/job-001 --region eu-north1 --platform gpu-h100-sxm --preset 1gpu-16vcpu-200gb --billing preemptible"
```

**Step 4: Kill-resume proof procedure**
1. Run Job 1 (kids 1-10) → COMPLETE
2. Record SHA256 of all output files for kids 1-10
3. Kill the Job (or simulate preemption)
4. Re-run Job from beginning (kids 1-10)
5. Compare SHA256 → must match exactly
6. Continue kids 11-20 in the re-run
7. Repeat for Jobs 2-20 (kids 11-20, 21-30, ..., 191-200)
8. Generate summary.json with proof

**Step 5: Cost tracking**
- Track total GPU hours across all 20 Jobs
- Record spot price fluctuations
- Calculate cost per kid with/without caching
- Prove kill-resume didn't increase cost disproportionately

### 3.8 Parallel Execution Pattern
**Run Jobs in parallel using shell/batch:**
```bash
# Create all 20 jobs in background
for i in $(seq 1 20); do
  nebius ai job create ... --name "job-${i}" &
done

# Wait for all to complete
wait

# Or use xargs for parallel submission
seq 1 20 | xargs -P 10 -I{} nebius ai job create ...
```

### 3.9 Weight Caching Benefits
**Without caching:** Each Job downloads 127 GB weights → ~89.9 s per model load
**With caching:** Keep weights on persistent bucket → subsequent Jobs load in ~10-20 s

**Impact on kill-resume:**
- If Job is killed mid-run, next re-run loads weights faster from cache
- Reduces F (fixed cost) significantly
- Makes kill-resume more cost-effective

### 3.10 Module 3 Timeline
| Day | Gate | Exit Proof |
|---|---|---|
| Mon 21 – Sun 27 Dec | M3 / HW3 (due 21 Dec) | summary.json: 200 records, 10 spot Jobs, kill@50% → resume, regenerated = 0 target |
| Mon 28 Dec – Sun 3 Jan | Capstone build on MediaFactory `_template` | Your records: 100 img/voice + 10 video pipeline |
| Mon 4 – Sun 10 Jan | Capstone run + kill/resume demo | Cost report + eval baseline |

### 3.11 Key Takeaways
- [ ] **Preemptible = cheaper but volatile:** GPUs can be taken back at any time
- [ ] **Kill-resume proof:** You must prove re-running from start gives identical first-N outputs
- [ ] **Weight caching:** Critical for reducing fixed cost F across multiple runs
- [ ] **Parallel workers:** 10 workers = 1/10th wall time but ~1.7× cost (without caching)
- [ ] **summary.json is your M3 deliverable:** 200 records, 20 jobs, kill-resume proof, cost summary
- [ ] **Cost target:** Keep it reasonable (caching + parallel = ~$30-50 range vs $19,700 naive)
- [ ] **regenerated = 0 target:** No asset should be generated twice in kill-resume proof

### 3.12 Module 3 Exam Focus
Make sure you can explain:
1. Kill-resume pattern: how to survive preemptible GPU interruptions
2. Fixed cost F vs marginal cost c at scale (200 kids × 20 Jobs)
3. Weight caching: how it reduces F across Jobs
4. Parallel workers math: wall time vs cost tradeoff
5. summary.json structure: what must it contain?
6. Kill position strategy: why kill after job completes (not mid-asset)
7. SHA256 comparison: how to prove outputs match after resume
8. regenerated = 0 target: what it means and how to achieve it

---
*Quick-start generated as part of my-training module 3. Module 3 is the scale challenge: 200 kids × 20 preemptible Jobs with kill-resume proof.*