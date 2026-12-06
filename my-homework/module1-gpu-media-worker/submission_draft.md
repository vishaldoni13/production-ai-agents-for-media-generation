# Homework 1 submission draft — GPU Media Worker

Submit at: https://courses.datatalks.club/production-ai-agents-generative-media/homework/module1
(File in the values from your run's `metrics.json` / `answers_summary.md` — never invent a measurement.)

**Q1 Creative idea:** *Leo's ten little journeys* — a picture book following one boy (dark curly hair,
teal jacket, orange backpack) through ten small adventures: stargazing, library, garden, market, train,
beach, forest, workshop, rainy-day rainbow, and a birthday surprise. I chose it because one consistent
character across scenes is the real production problem of Module 1, and the same idea scales to
Homework 3's batch run and a possible storybook capstone.

**Q2 Model:** Sana — `Efficient-Large-Model/Sana_1600M_1024px_diffusers` (revision `ac0da2ff55fbe434795be0dce883042e4d49e2fc`)

**Q3 Modality:** Image

**Q4 How did you run it:** Endpoint

**Q5 GPU:** L40S

**Q6 Median generation time per asset (s):** `<TODO from metrics.json: t_gen_median_s>`

**Q7 Projected cost per asset at N=1000 (USD):** `<TODO from metrics.json: cost.projected_compute_usd_per_asset["1000"]>`

**Breakeven vs per-call API:** `<TODO after recording API price + source + date here: $___/image from ___>`

## Learning-in-public post draft

> Completed Module 1 of Production AI Agents for Generative Media!
>
> I ran Sana on Nebius Serverless AI and generated this picture-book illustration (attached).
> It takes `<Z>` s to generate one asset (median of 10).
> At 1000 assets, one costs about `$<X>`.
>
> The idea: Leo's ten little journeys — the same boy, ten tiny adventures, one fixed seed.
>
> My code: `<LINK>`
>
> @DataTalksClub @Nebius

## Cleanup checklist

- [ ] Endpoint stopped/deleted in console right after the run
- [ ] Billing → Usage checked the next day (nothing still billing)
- [ ] No tokens/keys in committed files or screenshots
