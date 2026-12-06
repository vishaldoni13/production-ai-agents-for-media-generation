# Homework 1 — GPU Media Worker: my run pack

**Idea:** *Leo's ten little journeys* — a consistent-character picture book (10 scenes, same boy, same seed).
Chosen because it reuses cleanly in Homework 3 (factory scale) and can grow into a storybook-factory capstone.

## B-decision: model + how to run (locked)

| Decision | Choice | Why |
|---|---|---|
| Modality | Image | Cheapest/fastest loop; spend credits on learning, not queue time |
| Model | Sana — `Efficient-Large-Model/Sana_1600M_1024px_diffusers` rev `ac0da2ff55fbe434795be0dce883042e4d49e2fc` | Course default; 1-click Endpoint template; pinned revision in `code/models.py` |
| GPU | L40S (`gpu-l40s-a`, 1gpu-8vcpu-32gb), preemptible | Enough VRAM for Sana; spot ≈ $0.75/h snapshot in module README (2026-11-16) — **verify current price before running and record the actual one** |
| Run mode | Endpoint called from laptop | No DevLab regular-price clock; model load amortized by the server; stop = billing stops |
| Seed | Fixed `7` for all scenes | Controls reproducibility so scene changes are the only variable |

## Run it (A-path)

**0. One-time setup** (per module README): join Builder Program, redeem AI Cloud promo code in
Billing, then at repo root: `uv sync --extra notebooks`

**1. Create the Endpoint** (console): Serverless AI → Create Endpoint → template `sana`
(preemptible L40S). Note the time you click Create — that's your `--startup-s`.
Wait until RUNNING, open the endpoint to get its URL + token. **Never commit/paste the token**
(the script stores it in the git-ignored course `code/.env` via `common.setup_endpoint()`).

**2. Generate + measure** (one run = one ready-wait, ten generations):

```bash
cd my-homework/module1-gpu-media-worker
uv run python run_homework1.py --mode endpoint \
  --startup-s <seconds from Create-click to RUNNING> \
  --price-per-hour <actual $/h you paid> \
  --api-price <closest per-call API $/asset, if found>
```

Outputs land in `runs/<timestamp>/`: `scene-01.png … scene-10.png`, `metrics.json` (all latencies,
sha256 per asset for reproducibility), `answers_summary.md` (Q2–Q7 filled).

**3. Cost math check before you submit:** `cost/asset@N = F/N + c`, with `F = r·(startup+ready)`,
`c = r·median(t_gen)`. Offline sanity check anytime: `python3 run_homework1.py --self-test`

**4. STOP the Endpoint in the console immediately**, then check Billing → Usage the next day.
An idle RUNNING Endpoint bills every second. This step is part of the homework, not housekeeping.

## Finding the API price (Q7/breakeven honesty rule)

Search the closest paid text-to-image API for an equivalent model (e.g. a hosted Sana/FLUX-class
endpoint), note $ per image + source URL + date in `submission_draft.md`, then re-run just the cost
step with `--api-price`. If no equivalent exists, say so in the submission — honest answers count.

## Troubleshooting

- `502` on first calls → normal while weights load; `wait_ready()` already polls `/v1/models`.
- Preempted mid-run → recreate Endpoint (preemptible default), re-run; keep all 10 latencies, median is robust — don't silently drop outliers.
- Wrong-model error → the template must serve `Efficient-Large-Model/Sana_1600M_1024px_diffusers`; check the endpoint's model list.
