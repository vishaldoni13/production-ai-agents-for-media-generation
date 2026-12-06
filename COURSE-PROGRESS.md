# COURSE-PROGRESS.md — Production AI Agents for Generative Media

> Persistent tracker. **Never overwrite history — append to the Evidence Log.**
> Status convention: NOT STARTED · IN PROGRESS · IMPLEMENTED · TESTED ·
> REVIEWED · SUBMISSION READY · SUBMITTED · COMPLETED
> `IMPLEMENTED` ≠ submitted ≠ officially accepted. No status above IMPLEMENTED
> without command output / artifact evidence recorded below.

- **Learner profile:** DevOps Engineer, ~5 yrs — Linux/Debian, Docker/Compose,
  Kubernetes+RKE2, Helm, Ansible, Jenkins CI/CD, Nexus, monitoring/logging,
  Python/API automation, LiteLLM, MCP servers, AI-assisted DevOps tooling.
  **Goal:** Agentic AI / AI Platform / MLOps / Production AI Infra roles —
  *not* prompt engineering or content creation.
- **Source of truth (inspected 2026-12-06):** this repo.
  `origin = github.com/vishaldoni13/production-ai-agents-for-media-generation`
  `upstream = github.com/DataTalksClub/production-ai-agents-for-media-generation`
  Course docs: https://datatalks.club/docs/courses/production-ai-agents-generative-media/
  Playlist: linked in root README Quick Links.
- **Official outcome** (`course.yaml`): *"Build, scale and monitor agents that
  run image, video and audio models on serverless GPUs, and know what each
  asset costs."* Prerequisites: Python, Docker basics, HTTP APIs, CLI.
  **Not covered by design:** diffusion maths, foundation-model training, CUDA,
  Kubernetes, RAG, LLM fundamentals (README FAQ).

## Architecture (official: Personalized Media Factory)

```mermaid
flowchart LR
  R[Record / brief<br/>CSV row + constraints] --> P[Planner LLM<br/>M2: PydanticAI]
  P --> T{GPU tools<br/>MCP / typed calls}
  T --> S[(Serverless Endpoints<br/>online serving)]
  T --> J[(Serverless Jobs<br/>async batch / spot)]
  S --> A[Image / voice / video assets]
  J --> A
  A --> O[(Object storage<br/>S3-compatible)]
  A --> V[Judge / checks<br/>Module 2 + 4]
  V -->|RETRY with fix| P
  V -->|PASS| O
  A -.-> TR[MLflow traces<br/>events.jsonl per run]
  TR -.-> SLO[SLO: success rate<br/>p95 time · cost/accepted]
```

## Module tracker

### Module 0 — Welcome & foundations
| Item | Status | Evidence / next |
|---|---|---|
| Architecture understanding | IN PROGRESS | Factory flow taught M1 session; quiz pending |
| Dev environment (`uv sync`) | NOT STARTED | Sandbox has no `.venv`/pydantic, no Nebius creds — verify on learner machine |
| Nebius account + credits | NOT STARTED | Builder Program: $25 on join + $50 after HW2 (root README) |

### Module 1 — Consistent Media Generation on Serverless GPUs (16 Nov–6 Dec 2026)
Lessons: 01 Landscape · 01b Consistency · 02 First generation · 03 Containers ·
04 Serving vs batch · 05 Measuring costs.

| Item | Status | Evidence |
|---|---|---|
| Concepts 01/01b/02/03/04/05 | IN PROGRESS | Taught from graph (`graphify explain` Identity/Seed/calculate_cost/Breakeven/batch_inference/models) — hands-on validation + quiz still pending |
| **HW1 GPU Media Worker** (10 assets, 1 run, cost + breakeven) | **IMPLEMENTED (not run)** | `my-homework/module1-gpu-media-worker/` — `run_homework1.py` compiles; cost `--self-test` passes on *fake* numbers. No GPU run yet: no token/GPU in sandbox. **Due Mon 7 Dec 2026** |
| Capstone proposal (1 page) | IMPLEMENTED (draft) | `my-homework/module1-gpu-media-worker/capstone_proposal_draft.md` — not submitted; numbers TBD from HW1 |

### Module 2 — Multi-Agent Media Workflows (7–13 Dec 2026)
Lessons: 2.1 Env prep (Sana + Wan2.2 Endpoints) · 2.2 PydanticAI agent, tool
calls via `NamedCallback` · 2.3 Agent starts/stops GPUs, keyframes in one Job ·
2.4 Judge `PASS/RETRY`, enforced in code before video.
**HW2 Media Agent** (due 14 Dec): HW1 idea/model → agent + separate judge,
≤ retry limit, trace printed, nothing left running (`nebius ai endpoint/job list`).
Status: NOT STARTED (builds directly on HW1 — another reason HW1 cannot slip).

### Module 3 — Batch Media Generation at Scale (14–20 Dec 2026)
Lessons: 3.1 Batch Jobs · 3.2 Spot + interruption/resume · 3.3 Cost per usable
output · 3.4 Run limits (`budget_usd`, timeouts, min acceptance rate).
**HW3 Factory Scale Challenge** (due 21 Dec): 200 records (`kids.csv`), 10
parallel spot Jobs (`--preemptible --follows-spot-price`, each `--timeout`),
image+voice all records, video 10-record sample; cancel ≥1 Job ~50%, resume
same `run_id`; submit `summary.json` (Q1–Q10 incl. regenerated count — target 0).
⚠️ **Quota lead-time action (do during M1/M2):** new accounts have 2+2 VMs/region;
HW3 needs ≥10 preemptible VMs + 10 disks + allocations. Request early (§3.1).
Status: NOT STARTED. Note: `03-…/code/` empty at inspection — follow lesson
pages + `examples/mediafactory/` (batch implementation).

### Module 4 — Evaluation, Observability & Production (21–27 Dec 2026)
Lessons: 4.1 Golden set + human labels vs judge, quality baseline ·
4.2 LoRA style fine-tune + regression gate (**optional, most expensive**) ·
4.3 MLflow tracing → success rate / p95 / cost-per-accepted ·
4.4 SLO + go/no-go. No homework; outputs land in capstone brief.
Status: NOT STARTED. `04-…/code/` empty at inspection — lesson pages + MediaFactory.

### Capstone (submit 15 Jan 2027 Attempt 1 · reviews 22 Jan · Attempt 2: 29 Jan / 5 Feb)
Official acceptance (`projects/README.md`): ≥2 GPU media models · async Jobs with
IDs/persisted state/resume · batch 100 image/audio + 10 video · golden-set eval ·
per-record trace + success/p95/cost-per-accepted · SLO pass/fail + go/no-go ·
Nebius Serverless AI · MIT, OpenAI- & S3-compatible · public + peer-review 3 peers.
Rubric (0/1/2): System, Agent, Media, Cost, Reliability, Observability,
Reproducibility, Presentation. Reliability 2 = *killed run resumes without
redoing finished work* — the DevOps centerpiece.

**Idea evaluation (proposed, decision gate after HW2):**

| Idea | Course alignment | DevOps value | GPU cost | Time risk |
|---|---|---|---|---|
| **Personalized animated storybook factory** (HW1 Leo → HW3 kids records) | ★★★★★ native path | ★★★★ batch/resume/cost | Low–med (image+voice bulk, video sample) | Lowest — HW1–3 continuity |
| Product-ad generator | ★★★★★ HW2 native (`product_ad` app) | ★★★★ video async Job | Med (video-heavy) | Medium |
| Video localization pipeline | ★★★★ | ★★★★★ platform story | Med–high | Medium–high (extra STT/align work) |
| Paper→explainer video | ★★★ | ★★★ | Med | Medium (content parsing) |
| Marketing media factory | ★★★★ | ★★★★ | Med | Medium (scope creep) |

**Tentative primary:** animated storybook factory, DevOps-framed (batch rendering
platform). Revisit at HW2 gate. Status: IN PROGRESS (draft only).

## Weekly execution schedule (official dates; hours = recommendation)

| Week | Official gate | Plan | Exit evidence |
|---|---|---|---|
| 6–7 Dec | HW1 + proposal due **7 Dec** | Nebius setup → Sana Endpoint (preemptible L40S) → 10-asset run → stop Endpoint → fill Q1–Q7 → submit | `metrics.json`, answers, submission confirmation |
| 7–13 Dec | M2 / HW2 due 14 Dec | PydanticAI agent + GPU tools + judge loop on HW1 idea; **request M3 quota now** | trace log, judge criteria, post link |
| 14–20 Dec | M3 / HW3 due 21 Dec | Predict → 200×10 spot Jobs → kill/resume proof → `summary.json` | Q1–Q10, regenerated=0 proof |
| 21–27 Dec | M4 capstone brief | Golden set, MLflow trace metrics, SLO + go/no-go applied to HW3 run | `evals.json`, `trace_metrics.json`, `slo.md` |
| 28 Dec–15 Jan | Capstone Attempt 1 | Build on `examples/mediafactory/applications/_template`, own records/models, kill-resume demo, README | rubric self-check ≥2 per area |
| 16–22 Jan | Peer reviews | Review 3 peers honestly against rubric | reviews submitted |

## Knowledge assessment (DevOps → this course)

**Transfers directly:** Docker→GPU worker images · K8s Job→Serverless Job ·
service→Endpoint · Helm/Ansible config→pinned specs/env · Jenkins gates→judge/
regression gates · Prometheus habits→MLflow traces/SLOs · Nexus→model cache/
object storage · troubleshooting→502/preemptible/OOM-VRAM diagnosis.

**Gaps to close *inside* modules (targeted, not blocking):**
Diffusers pipeline internals (dtype fp16/bf16 text-encoder/VAE, steps/guidance,
VRAM fit) · PydanticAI async tool calling + typed verdicts · Nebius
CLI/quota/buckets · judge labelling discipline (false-accept vs false-reject) ·
spot-price pages + budget/timeout flags · MLflow API basics.
**Out of scope (later roadmap):** K8s-based serving (vLLM/KServe), RAG, training.

## Cost control (official snapshots — verify live prices before every run)

| Item | Snapshot | Date read |
|---|---|---|
| Sana Endpoint preemptible L40S | $0.75/h while RUNNING | 2026-11-16 |
| DevLab L40S regular | $1.55/h | 2026-11-16 |
| H100 DevLab regular | $4.50/h | 2026-11-15 |
| 10-kid H100 Job (Lesson 04 ref) | ≈$2.60 regular / ≈$1.20 spot snapshot | 2026-11-14/15 |
| Builder credits | $25 join + $50 after HW2 | root README |

Rules: `--timeout` + `budget_usd` on every Job · preemptible preferred ·
stop/delete everything after · check Billing→Usage next day · never commit tokens.

## Evidence log

- **2026-12-06** — Source-first assessment completed (README, course.yaml,
  M1–M4 READMEs, HW1–3, capstone + rubric, MediaFactory SPEC §1–13 headings).
  Graphify graph built over this repo: 1,699 nodes / 2,907 edges / 134 communities
  (`graphify-out/`). HW1 run pack implemented + cost self-test passed on fake data;
  **no GPU execution yet** (no credentials/GPU in sandbox) — HW1 status stays
  IMPLEMENTED-not-run until a real `metrics.json` from Nebius exists.
- **2026-12-06** — This tracker created. Next gate: HW1 submission (due 7 Dec).
- **2026-12-06** — Sprint plan adopted (below). Target: **Capstone Attempt 1,
  submit by Fri 15 Jan 2027 23:59:59 UTC** (internal target 13 Jan);
  Attempt 2 (29 Jan submit / 5 Feb reviews) is the safety buffer, not the plan.

## Sprint plan to Attempt-1 submission (adopted 2026-12-06)

Official gates: HW1 due 7 Dec 2026 · HW2 due 14 Dec · HW3 due 21 Dec ·
M4 ends 27 Dec · **Capstone A1 submit 15 Jan 2027 23:59:59 UTC** · A1 reviews
by 22 Jan · A2 submit 29 Jan · final reviews 5 Feb 2027 (absolute last day).

### This week: Mon 7 – Sun 13 Dec (HW1 submit + all of Module 2)
| Day | Work | Exit evidence |
|---|---|---|
| Sun 6 Dec (today) | Approve HW1 cloud spend; create Nebius account/Builder credits; **request M3 quota ≥10 preemptible VMs/disks/allocations** (long lead time); create Sana preemptible L40S Endpoint, note startup seconds | Endpoint RUNNING + URL/token in git-ignored `.env` only |
| Mon 7 Dec | **HW1 run** (10 assets, 1 run) → stop Endpoint → fill Q1–Q7 + breakeven → learning-in-public post → **submit HW1** | `metrics.json`, submission confirmation |
| Tue 8 Dec | M2.1 env prep: Sana keyframe + Wan2.2 Endpoint via `gen.py` | keyframe + first clip paths logged |
| Wed 9 Dec | M2.2 PydanticAI agent, GPU tools, `NamedCallback` trace | trace printed, agent picks tools |
| Thu 10 Dec | M2.3 agent start/stop GPUs (`try/finally` cleanup — DevOps trap pattern), keyframe options in one Job | endpoint auto-stopped even on induced failure |
| Fri 11 Dec | M2.4 judge on known-verdict fixtures → typed PASS/RETRY enforced before video | judge confusion noted (false-accept/reject) |
| Sat 12 Dec | **HW2 run + submit** (due 14 Dec — buffer day); verify `nebius ai endpoint/job list` empty | HW2 confirmation |
| Sun 13 Dec | Buffer/re-run failures; M1+M2 quiz; lock capstone records/models from HW1/HW2 measurements | tracker updated |

### Following weeks
| Week | Gate | Exit evidence |
|---|---|---|
| 14–20 Dec (M3) | HW3 due 21 Dec | Predicted vs actual wall-time/cost; 200 records / 10 spot Jobs; kill ~50% → resume same `run_id`; `summary.json` (regenerated = 0 target) |
| 21–27 Dec (M4) | Capstone brief | Golden set + human labels vs judge; MLflow `trace_metrics.json`; SLO + go/no-go. Skip optional LoRA 4.2 unless ahead of schedule (most expensive lesson) |
| 28 Dec–3 Jan | Capstone build | Own records (100 img/voice, 10 video) on MediaFactory `_template`: planner→tools→judge→S3, async video Job tickets |
| 4–10 Jan | Capstone run | Batch run + kill/resume demo + cost report + eval baseline |
| 11–15 Jan | **Submit A1 by 15 Jan 23:59:59 UTC** (internal: 13 Jan) | Rubric self-check: every area ≥1, target 2 on Reliability/Observability/Cost |
| 16–22 Jan | Peer reviews | Review 3 peer capstones against the 8-area rubric |
| Fallback | A2: 29 Jan / 5 Feb | Only if a rubric-2 area fails at the 13 Jan dry-run |
