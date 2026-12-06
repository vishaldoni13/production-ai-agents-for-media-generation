"""Homework 1 run pack: generate 10 assets in ONE run and measure cost the Lesson 05 way.

Reuses the course code in 01-consistent-media-generation-on-serverless-gpus/code/
(ImageGenerator, common.setup_endpoint/wait_ready/calculate-cost semantics).

Usage (Endpoint mode, the recommended path):
    uv run python run_homework1.py --mode endpoint --price-per-hour 0.75 --api-price <USD>

Pass the hourly price your run ACTUALLY paid (check Nebius pricing before you start).
`--api-price` is your per-asset API price for the breakeven calculation; omit it
and the breakeven is reported as a TODO instead of being invented.

Offline check of the cost math (no GPU, no imports beyond the stdlib):
    python3 run_homework1.py --self-test
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import statistics
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
COURSE_CODE = HERE.parents[1] / "01-consistent-media-generation-on-serverless-gpus" / "code"


def calculate_cost(startup_s, ready_s, latency_s, price_per_hour,
                   counts=(1, 10, 100, 1000), api_price=None):
    """Mirror of course common.calculate_cost(): F = r*(startup+ready), c = r*median(t)."""
    rate = price_per_hour / 3600.0
    t_gen = statistics.median(latency_s)
    marginal = rate * t_gen
    fixed = rate * (startup_s + ready_s)
    breakeven = None
    if api_price is not None:
        breakeven = max(1, math.ceil(fixed / (api_price - marginal))) if api_price > marginal else 0
    return {
        "t_gen_median_s": t_gen,
        "marginal_compute_usd_c": marginal,
        "fixed_run_usd_F": fixed,
        "projected_compute_usd_per_asset": {str(n): fixed / n + marginal for n in counts},
        "breakeven_assets_vs_api": breakeven,  # 0 = API beats even the marginal cost
    }


def asset_record(path: Path) -> dict:
    data = path.read_bytes()
    return {"file": path.name, "bytes": len(data),
            "sha256": hashlib.sha256(data).hexdigest()}


def build_prompt(character: str, style: str, scene: str) -> str:
    return f"{character}, {scene}, {style}"


def self_test() -> None:
    fake = [4.1, 4.4, 4.42, 4.3, 4.6, 4.2, 4.5, 4.4, 4.3, 4.9]
    out = calculate_cost(startup_s=0.0, ready_s=180.0, latency_s=fake,
                         price_per_hour=0.75, api_price=0.01)
    print(json.dumps(out, indent=2))
    assert abs(out["t_gen_median_s"] - statistics.median(fake)) < 1e-9
    assert out["projected_compute_usd_per_asset"]["1000"] < out["projected_compute_usd_per_asset"]["10"]
    print("self-test OK (fake numbers only — not a homework result)")


def main() -> int:
    ap = argparse.ArgumentParser(description="Module 1 Homework 1: 10 assets, one run, measured cost")
    ap.add_argument("--mode", choices=("endpoint", "local"), default="endpoint",
                    help="endpoint = Nebius Endpoint from this machine (recommended); "
                         "local = load Sana on a local CUDA GPU (DevLab)")
    ap.add_argument("--count", type=int, default=10, help="assets in this single run (homework: 10)")
    ap.add_argument("--price-per-hour", type=float, default=None,
                    help="USD/hour your run paid. Required for honest Q7/breakeven answers.")
    ap.add_argument("--api-price", type=float, default=None,
                    help="per-asset USD price of the closest per-call API (for breakeven)")
    ap.add_argument("--startup-s", type=float, default=0.0,
                    help="seconds from clicking 'Create Endpoint' in the console until RUNNING, "
                         "if you timed it. Added to the fixed cost F.")
    ap.add_argument("--self-test", action="store_true", help="check the cost math offline and exit")
    args = ap.parse_args()

    if args.self_test:
        self_test()
        return 0

    spec = json.loads((HERE / "prompts.json").read_text(encoding="utf-8"))
    scenes = spec["scenes"][: args.count]
    if len(scenes) < args.count:
        ap.error(f"prompts.json has only {len(spec['scenes'])} scenes, asked for {args.count}")

    sys.path.insert(0, str(COURSE_CODE))
    from image import ImageGenerator  # noqa: E402  (course code)
    from models import SANA  # noqa: E402  (course code)

    out_dir = HERE / "runs" / datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    out_dir.mkdir(parents=True, exist_ok=False)

    ready_s, load_s = 0.0, None
    if args.mode == "endpoint":
        import common  # noqa: E402  (course code)

        base, token = common.setup_endpoint()
        print("Waiting for Endpoint readiness (/v1/models)...")
        t0 = time.perf_counter()
        common.wait_ready(base, token)
        ready_s = time.perf_counter() - t0
        print(f"Endpoint ready after {ready_s:.1f}s of polling "
              "(plus console startup time if you passed --startup-s)")
        gen = ImageGenerator(endpoint=base, token=token, model=SANA.model)
    else:
        gen = ImageGenerator.local()
        load_s = gen.load_s

    assets, latencies = [], []
    for i, scene in enumerate(scenes, start=1):
        prompt = build_prompt(spec["character"], spec["style"], scene)
        out_path = out_dir / f"scene-{i:02d}.png"
        print(f"[{i}/{len(scenes)}] {scene}")
        gen.generate_image(prompt, out=out_path, seed=spec["seed"], size=spec["size"])
        latencies.append(gen.last_s)
        assets.append({"scene": scene, "prompt": prompt,
                       "gen_s": gen.last_s, **asset_record(out_path)})

    cost = None
    if args.price_per_hour:
        # Fixed basis: console startup + ready-wait (Endpoint) or model load (local).
        fixed_basis_s = args.startup_s + ready_s + (load_s or 0.0)
        cost = calculate_cost(args.startup_s, ready_s + (load_s or 0.0),
                              latencies, args.price_per_hour, api_price=args.api_price)
    else:
        print("WARNING: no --price-per-hour given, so cost/Q7/breakeven are NOT computed. "
              "Re-run the cost step with the price your run paid.")

    metrics = {
        "schema_version": 1,
        "mode": args.mode,
        "idea": spec["idea"],
        "model": SANA.model,
        "model_revision": SANA.model_revision,
        "gpu_expected": SANA.gpu,
        "seed": spec["seed"],
        "size": spec["size"],
        "startup_s": args.startup_s,
        "ready_wait_s": ready_s,
        "load_s": load_s,
        "latency_s": latencies,
        "t_gen_median_s": statistics.median(latencies),
        "price_per_hour_usd": args.price_per_hour,
        "api_price_usd": args.api_price,
        "cost": cost,
        "assets": assets,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "status": "complete",
    }
    (out_dir / "metrics.json").write_text(json.dumps(metrics, indent=2) + "\n", encoding="utf-8")

    summary = [
        "# Homework 1 — measured answers (generated by run_homework1.py)",
        "",
        f"- Q2 Model: `{SANA.model}` (revision `{SANA.model_revision}`)",
        "- Q3 Modality: Image",
        f"- Q4 Ran on: {'Endpoint' if args.mode == 'endpoint' else 'DevLab (local GPU)'}",
        f"- Q5 GPU: {SANA.gpu} (confirm the preset you actually created in the console)",
        f"- Q6 Median generation time per asset: **{metrics['t_gen_median_s']:.2f} s** (median of {len(latencies)})",
    ]
    if cost:
        summary += [
            f"- Q7 Projected cost per asset at N=1000: **${cost['projected_compute_usd_per_asset']['1000']:.5f}**",
            f"  - fixed cost F = ${cost['fixed_run_usd_F']:.5f} (startup+ready+load, once per run)",
            f"  - marginal cost c = ${cost['marginal_compute_usd_c']:.5f} per asset",
        ]
        be = cost["breakeven_assets_vs_api"]
        summary.append(
            f"- Breakeven vs API (${args.api_price}/asset): "
            + (f"**{be} assets**" if be else "API is cheaper than even marginal cost — self-hosting never wins at these times")
            if args.api_price else "- Breakeven vs API: TODO — find the closest per-call API price and re-run with --api-price")
    else:
        summary.append("- Q7 Projected cost per asset at N=1000: TODO — re-run with --price-per-hour <actual price>")
    (out_dir / "answers_summary.md").write_text("\n".join(summary) + "\n", encoding="utf-8")

    print(f"\nDone. {len(assets)} assets in {out_dir}")
    print(f"Median generation: {metrics['t_gen_median_s']:.2f}s")
    if cost:
        print(f"Projected cost/asset @N=1000: ${cost['projected_compute_usd_per_asset']['1000']:.5f}")
    print("NEXT (do not skip): stop/delete the Endpoint in the Nebius console, then check Billing → Usage.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
