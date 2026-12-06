# Module 4 Quick-Start: Evaluation, Observability & Production

## 🎯 Module 4 Goal
Build a **production-ready capstone** with golden set, MLflow traces, SLO go/no-go gates, and a kill-resume-enabled pipeline on MediaFactory `_template`.

## 📋 Module 4 Core Concepts

### 4.1 Golden Set (Reference Dataset)
**What it is:** A curated dataset of 100+ known-good outputs + expected metadata.

**Why it matters:** In production, you need to know if your pipeline degraded. The golden set is your "truth."

**Golden Set Structure:**
```json
{
  "golden_set_id": "leo-storybook-v1",
  "total_records": 100,
  "records": [
    {
      "record_id": "k01",
      "input": {
        "name": "Leo",
        "age": 8,
        "wish": "a telescope",
        "prompt": "A magical children's book illustration of Leo, an 8-year-old boy with dark curly hair and warm brown skin, wearing a teal jacket and a small orange backpack, standing on a snowy hill at night looking through a brass telescope at the stars"
      },
      "expected_output": {
        "illustration_png": "sha256:expected_hash_1",
        "style_compliance": "watercolor, no text, warm golden light",
        "subject_consistency": "Leo must look the same across all 10 scenes"
      },
      "metadata": {
        "model": "Sana 1.600M",
        "seed": 7,
        "gpu": "L40S",
        "generation_time_s": 1.2
      }
    }
    // ... 99 more records
  ]
}
```

### 4.2 MLflow Traces (Observability)
**What it is:** Track every run's inputs, outputs, metrics, and parameters in a central dashboard.

**Why it matters:** Debug production issues, reproduce results, understand cost patterns, and audit changes.

**MLflow Trace Structure (per asset):**
| Attribute | Value | Description |
|---|---|---|
| `run_id` | unique | MLflow run identifier |
| `model_name` | "Sana" | Which model was used |
| `revision` | "ac0da2ff..." | Model weight revision |
| `seed` | 7 | Random seed for reproducibility |
| `prompt` | "..." | The text prompt |
| `generation_time_s` | 1.2 | How long it took |
| `gpu_type` | "L40S" | GPU hardware |
| `price_per_hour` | 0.75 | Cost basis |
| `sha256_output` | "hash" | Output file integrity |
| `judge_score` | 4.5 | optional: from judge loop |
| `status` | "success"/"failed" | Run status |

**MLflow Quickstart:**
```bash
# Initialize MLflow tracking server
mlflow server --host 0.0.0.0 --port 5000

# Log a run from Python
import mlflow

with mlflow.start_run(run_name="leo_scene_01"):
    mlflow.log_param("model", "Sana")
    mlflow.log_param("seed", 7)
    mlflow.log_metric("generation_time_s", 1.2)
    mlflow.log_artifact("scene-01.png")  # upload output file
    mlflow.set_tag("environment", " Nebius Endpoint")
```

### 4.3 SLO (Service Level Objective) Go/No-Go
**What it is:** A pre-defined quality + cost gate that decides if a run is production-ready.

**SLO Components for Capstone:**
| SLO | Target | Go/No-Go Decision |
|---|---|---|
| **Cost per asset at N=1000** | ≤ $0.15/asset | If ❌ → go/no-go: NO-GO, optimize further |
| **Subject consistency (judge score)** | ≥ 3.5/5 | If ❌ → go/no-go: NO-GO, fix pipeline |
| **Generation success rate** | ≥ 95% | If ❌ → go/no-go: NO-GO, investigate failures |
| **Kill-resume success** | regenerated = 0 | If ❌ → go/no-go: NO-GO, fix caching |
| **Endpoint stop within 5 min** | 100% of runs | If ❌ → go/no-go: NO-GO, cleanup bug |

**Go/No-Go Decision Table:**
```
All SLOs met          → Attempt 1 SUBMIT ✓
1-2 SLOs failed       → Dry-run on 13 Jan, reassess
3+ SLOs failed        → Fix pipeline, retry later
Any critical SLO fail → NO-GO, must fix before submit
```

### 4.4 Capstone Pipeline on MediaFactory `_template`
**Your capstone architecture:**
```
┌─────────────────────────────────────────────────────────────┐
│                    CAPSTONE PIPELINE                       │
│                                                             │
│  1. INPUT: 100 kids' records (names, ages, wishes)         │ │
│  2. STEP 1: Sana → 100 illustrations (100 assets)          │ │
│  3. STEP 2: Qwen-Image-Edit → consistent Leo across scenes │ │
│  4. STEP 3: Kokoro → 100 greetings (100 audio assets)     │ │
│  5. STEP 4: Wan2.2 → 10 video clips (from selected images)│ │
│  6. STEP 5: ffmpeg → mix card + clip + greeting + music    │ │
│  7. OUTPUT: 100 complete greeting cards (PNG + MP4)         │ │
│  8. OBSERVABILITY: MLflow traces + golden set comparison   │ │
│  9. SLO CHECK: go/no-go gate → submit Attempt 1 or retry   │ │
│                                                             │
│  KILL-RESUME: All steps use preemptible L40S Endpoints/Jobs │ │
│           with kill-resume proof (summary.json pattern)    │ │
└─────────────────────────────────────────────────────────────┘
```

### 4.5 100 Image + 10 Video Pipeline breakdown
| Step | Assets | Model | GPU | Qty | Time per asset | Total time |
|---|---|---|---|---|---|---|
| 1. Illustration | 100 | Sana | L40S | 100 | ~1.2 s | ~2 min (parallel) |
| 2. Consistency edit | 100 | Qwen-Image-Edit | H100 | 100 | ~8.3 s | ~14 min |
| 3. Greeting (audio) | 100 | Kokoro-82M | L40S | 100 | ~1.88 s | ~3 min |
| 4. Clip (video) | 10 | Wan2.2-I2V-A14B | H100 | 10 | ~77 s | ~12 min (serial) |
| 5. Final mix (ffmpeg) | 10 | CPU/ffmpeg | CPU | 10 | ~0.6 s | negligible |
| **TOTAL** | | | | | | **~31 min** |

### 4.6 SLO Implementation Pattern
```python
# SLO go/no-go check after capstone run

def check_slo(metrics, golden_set_results):
    checks = {
        "cost_per_asset_1000": metrics["cost_per_asset_at_1000"] <= 0.15,
        "consistency_score": metrics["avg_judge_score"] >= 3.5,
        "success_rate": metrics["success_rate"] >= 0.95,
        "kill_resume": metrics["regenerated_count"] == 0,
        "endpoint_stopped": metrics["endpoint_stopped_within_5min"],
    }
    
    results = {name: "GO" if met else "NO-GO" for name, met in checks.items()}
    all_passed = all(met for met in checks.values())
    
    return {
        "checks": results,
        "all_passed": all_passed,
        "slo_status": "GO" if all_passed else "NO-GO"
    }

# Example usage
slo_result = check_slo(capstone_metrics, golden_set)
if slo_result["all_passed"]:
    submit_capstone_attempt_1()
else:
    print("SLO check failed, see details:")
    for name, status in slo_result["checks"].items():
        print(f"  {name}: {status}")
```

### 4.7 Golden Set Evaluation Pattern
**After generating 100 cards, evaluate against golden set:**

```python
def evaluate_against_golden(generated, golden_set):
    results = {
        "total": len(golden_set["records"]),
        "passed": 0,
        "failed_details": []
    }
    
    for golden_rec in golden_set["records"]:
        generated_rec = find_generated_by_id(generated, golden_rec["record_id"])
        
        if not generated_rec:
            results["failed_details"].append({
                "id": golden_rec["record_id"],
                "reason": "not_generated"
            })
            continue
        
        # Check SHA256 of illustration
        sha_match = generated_rec["illustration_sha256"] == golden_rec["expected_output"]["illustration_png"]
        
        # Check style compliance (simple keyword check)
        style_ok = all(kw in generated_rec["style_keywords"] 
                       for kw in golden_rec["expected_output"]["style_compliance"].split(","))
        
        # Check subject consistency (judge score or heuristic)
        consistency_ok = generated_rec["subject_consistency_score"] >= 3.0
        
        if sha_match and style_ok and consistency_ok:
            results["passed"] += 1
        else:
            results["failed_details"].append({
                "id": golden_rec["record_id"],
                "sha256_match": sha_match,
                "style_compliance": style_ok,
                "consistency": consistency_ok
            })
    
    results["pass_rate"] = results["passed"] / results["total"] if results["total"] > 0 else 0
    return results
```

### 4.8 Module 4 Timeline
| Day | Gate | Exit Proof |
|---|---|---|
| Mon 28 Dec – Sun 3 Jan | Capstone build on MediaFactory `_template` | Your records: 100 img/voice + 10 video pipeline |
| Mon 4 – Sun 10 Jan | Capstone run + kill/resume demo | Cost report + eval baseline |
| Mon 11 – Thu 15 Jan | Submit Attempt 1 by 15 Jan 23:59:59 UTC (internal target 13 Jan) | Rubric self-check: every area ≥1, target 2 on Reliability/Observability/Cost |
| Mon 16 – Sun 22 Jan | Peer reviews | Review 3 peer capstones against 8-area rubric |
| Mon 23 – Sun 29 Jan | Capstone Attempt 2 (safety net) | Only if Attempt 1 had rubric-2 area fail at 13 Jan dry-run |
| Mon 1 – Sun 5 Feb | Absolute last day final reviews | All capstone reviews complete |

### 4.9 Key Takeaways
- [ ] **Golden set = production truth:** 100+ known-good outputs you compare against every run
- [ ] **MLflow traces = observability:** Every run's inputs, outputs, metrics, params in one dashboard
- [ ] **SLO go/no-go = production gate:** 5 SLOs must pass to submit Attempt 1
- [ ] **Cost target:** ≤ $0.15/asset at N=1000 (from HW1 math, scaled with caching + parallel)
- [ ] **Kill-resume proof:** regenerated = 0 across all pipeline steps
- [ ] **100 img + 10 video:** Your capstone concrete output — finish in ~31 min with parallel execution
- [ ] **Rubric areas:** Reliability, Observability, Cost, Consistency, Quality, SLO, Kill-Resume, Learning-in-Public
- [ ] **Attempt 1 target:** 13 Jan 2027 (internal), submit by 15 Jan 2027 23:59:59 UTC
- [ ] **Attempt 2 safety net:** 29 Jan 2027, only if a rubric-2 area failed at the 13 Jan dry-run

### 4.10 Module 4 Exam Focus
Make sure you can explain:
1. Golden set purpose and structure: why it matters for production ML
2. MLflow trace schema: what to log per run (params, metrics, artifacts, tags)
3. SLO design: 5 SLOs for capstone + go/no-go decision logic
4. Cost target derivation: from HW1 F/N + c, scaled to 1000 assets with caching
5. Kill-resume at scale: how to prove across 100+ assets + 10 videos
6. Pipeline steps: 100 img → 10 video → final cards
7. SLO failure modes: what to do when cost/consistency/judge targets are missed
8. Peer review rubric: 8 areas they'll judge your capstone on

---
*Quick-start generated as part of my-training module 4. Module 4 wraps everything: golden set, observability, SLO, and capstone submission.*