# Capstone proposal draft (ONE PAGE — draft at end of Module 1, revisit after Modules 2–4)

Seed idea (from Homework 1): **Personalized Storybook Factory** — per-child storybook page set.
Status: DRAFT. Do not submit until Modules 2–4 add the agent/judge, scale, and eval/SLO layers.
Full template: `projects/proposal-template.md`.

## 1. Problem and user
Parents/gift organizers who want a personalized illustrated storybook page + short voice greeting
+ animated keepsake clip per child, from a wishlist record. Every child gets a consistent hero
(their described character) across image, voice intro, and clip.

## 2. Input records
- Dataset: `<synthetic CSV you create — no real personal data>`
- Schema: `id,name,age,wishlist,style` (+ optional `hero_description`)
- Target: 100 records image/speech, 10 sampled records video

## 3. GPU media models (fill exact revision + licence link at proposal time)
| Role | Model ID & revision | Modality | GPU / preset | Licence |
|---|---|---|---|---|
| Keyframe image | Sana (from HW1 measurements) | text-to-image | L40S | Apache-2.0 |
| Voice greeting | Kokoro-82M | text-to-speech | L40S | Apache-2.0 |
| Animation (async) | Wan2.2 image-to-video | image-to-video | H100 (async Job) | Apache-2.0 |

## 4. Pipeline & quality checks (Module 2/3/4 will specify)
Brief → Planner (LLM) → GPU tools → Judge/checks → Object storage.
Async step: video generation as a ticketed GPU Job with resume.
Judge criteria (draft): (1) hero/wishlist object clearly visible, (2) no readable text/watermark.

## 5. Budget estimate (fill from HW1 measured t_gen + actual prices)
- r_L40S = `<$/h>/3600 = $/s` · c_image = r·t_gen_image · F_image = r·(startup+ready)
- Same for speech; video on H100 rate. Total = Σ(F·workers + c·records·1.2 retries).
- Target: full batch well under the run budget; report cost per *accepted* asset in Module 4.
