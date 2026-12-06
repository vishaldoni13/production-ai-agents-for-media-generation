# Graph Report - production-ai-agents-for-media-generation  (2026-12-06)

## Corpus Check
- 137 files · ~74,444 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 23 file(s) not represented in the graph (top: .ipynb 7, .csv 5, (none) 4)

## Summary
- 1699 nodes · 2907 edges · 134 communities (114 shown, 20 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 239 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- MediaFactory Application Config
- Course Homework and Capstone
- Budget and Marginal Cost
- MediaFactory Application Template
- Core Contracts and Tracing
- Module 1 Cost Models
- Module 2 Agent Utilities
- Result Reports and Storage
- CLI and Fine-tuning Jobs
- Tech Stack Diagram
- MediaFactory Worker Adapters
- Nebius Job Tickets
- Course Metadata Config
- Module 1 Homework Form
- Cohort Curriculum Config
- Consistency Kinds and Models
- Module 1 Batch Inference
- MediaFactory Offline Tests
- Module 2 GPU Utilities
- Module 2 Homework Form
- Module 3 Homework Form
- Generation Spec Contracts
- Module 1 Shared Helpers
- Disk Storage Backend
- What Consistent Means
- Models Concepts
- Lora Config
- Capstone Requirements
- Cost Concepts
- Ops Concepts
- 03 Gpu Tools
- Image Concepts
- Share Card
- Cli Concepts
- Course Cover 2026
- Social Preview
- Batch Inference
- Batch Inference
- Config Concepts
- Dates 2026
- Diagram Agent Gpu Tools
- 02 Agent
- Cost Concepts
- Module 3 Cover
- 05 Measuring Costs
- Batch Inference
- Models Concepts
- Module 4 Cover
- 05 Measuring Costs 02
- 01 Evaluating Media Quality
- Mediagen Capstone
- Application Concepts
- Models Concepts
- Models Concepts
- Config Concepts
- Module 1 Cover
- 03-Batch-Media-Generation-At-Scale Readme
- Application Concepts
- Application Concepts
- Application Concepts
- Application Concepts
- Course Cover
- Diagram Batch Scale
- Module 0 Cover
- Module 2 Cover
- 05 Measuring Costs 03
- Module Concepts
- Job Gen
- Module Concepts
- Module Concepts
- Module Concepts
- Application Concepts
- Models Concepts
- Models Concepts
- Social Square 2026
- 05 Measuring Costs 04
- Batch Inference
- Batch Inference
- Events Concepts
- Application Concepts
- Application Concepts
- Application Concepts
- Models Concepts
- Course Cover
- 04 Serving Vs Batch
- H100 K01 Clip
- H100 K01 Illustration
- Batch Inference
- Application Concepts
- Rubric Concepts
- Application Concepts
- Rubric Concepts
- Rubric Concepts
- Models Concepts
- Nebius Logo Color
- 05 Measuring Costs 01
- 1 Dream Illustration
- 2 Christmas Gift
- 2B Gift Under Stars
- 02 First Image
- Application Concepts
- Models Concepts
- Models Concepts
- Models Concepts
- Diagram Course Roadmap
- Diagram Media Factory
- Batch Inference
- Common Concepts
- 2B Gift Under Stars
- Application Concepts
- Partners Dark
- Application Concepts
- Application Concepts
- Application Concepts
- Capstone Requirements
- Partners Light
- 02 First Image
- Diagram Evals Tracing Slo
- Diagram Evals Tracing Slo
- Diagram Evals Tracing Slo
- Nebius Academy Logo Light
- 04 Serving Vs Batch
- 04 Serving Vs Batch
- Diagram Batch Scale
- Nebius Academy Logo Dark
- Nebius Logo White
- 02 First Generation
- 02 First Generation
- 05 Measuring Costs
- 04 Serving Vs Batch
- Ofl Concepts
- H100 K01 Illustration
- Diagram Media Factory
- Pyproject Concepts

## God Nodes (most connected - your core abstractions)
1. `GenerationSpec` - 48 edges
2. `run_batch()` - 44 edges
3. `run_record()` - 33 edges
4. `run_batch_specs()` - 31 edges
5. `run_single()` - 29 edges
6. `run()` - 27 edges
7. `_execute_spec()` - 27 edges
8. `Personalized Media Factory Specification` - 26 edges
9. `reconcile_or_submit()` - 24 edges
10. `ResultReport` - 23 edges

## Surprising Connections (you probably didn't know these)
- `Cost per usable output (not cost per asset)` --semantically_similar_to--> `Projected cost per card = F/N + c`  [INFERRED] [semantically similar]
  03-batch-media-generation-at-scale/03-optimizing-cost.md → 01-consistent-media-generation-on-serverless-gpus/05-measuring-costs.md
- `MLflow (run tracing)` --semantically_similar_to--> `Projected cost per card = F/N + c`  [INFERRED] [semantically similar]
  04-evaluation-observability-production/03-tracing-mlflow.md → 01-consistent-media-generation-on-serverless-gpus/05-measuring-costs.md
- `Capstone Project: Production Multimodal Agent` --semantically_similar_to--> `Factory Scale Challenge (200 records, 10 spot Jobs)`  [INFERRED] [semantically similar]
  projects/README.md → cohorts/2026/homework/03-batch-media-generation-at-scale/homework.md
- `make_images()` --calls--> `load_pipeline()`  [INFERRED]
  02-multi-agent-media-workflows/code/job_gen.py → 01-consistent-media-generation-on-serverless-gpus/code/common.py
- `Homework 2: Media Agent` --conceptually_related_to--> `Pydantic AI`  [INFERRED]
  cohorts/2026/homework/02-multi-agent-media-workflows/homework.md → README.md

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Consistent media generation scene group** — 01_consistent_media_generation_on_serverless_gpus_assets_02_first_image_christmas_telescope_asset, 01_consistent_media_generation_on_serverless_gpus_assets_02_first_image_media_generation_consistency, 01_consistent_media_generation_on_serverless_gpus_assets_02_first_image_holiday_visual_theme [INFERRED 0.75]
- **Named generation models compared across loading and generation panels** — 01_consistent_media_generation_on_serverless_gpus_assets_05_measuring_costs_01_time_sana, 01_consistent_media_generation_on_serverless_gpus_assets_05_measuring_costs_01_time_wan2_2_i2v, 01_consistent_media_generation_on_serverless_gpus_assets_05_measuring_costs_01_time_kokoro [INFERRED 0.75]
- **Cost optimization strategies comparison** — 01_consistent_media_generation_on_serverless_gpus_assets_05_measuring_costs_02_cost_vs_n_current_worker, 01_consistent_media_generation_on_serverless_gpus_assets_05_measuring_costs_02_cost_vs_n_clip_weights_cached, 01_consistent_media_generation_on_serverless_gpus_assets_05_measuring_costs_02_cost_vs_n_clip_generation_twice_as_fast [EXTRACTED 0.75]
- **Self-hosting breakeven vs API comparison** — 01_consistent_media_generation_on_serverless_gpus_assets_05_measuring_costs_03_breakeven_chart, 01_consistent_media_generation_on_serverless_gpus_assets_05_measuring_costs_03_breakeven_api_line, 01_consistent_media_generation_on_serverless_gpus_assets_05_measuring_costs_03_breakeven_regular_breakeven_at_15_clips, 01_consistent_media_generation_on_serverless_gpus_assets_05_measuring_costs_03_breakeven_spot_breakeven_at_5_clips [INFERRED 0.75]
- **Depicted winter night dream scene** — 01_consistent_media_generation_on_serverless_gpus_assets_1_dream_illustration_image, 01_consistent_media_generation_on_serverless_gpus_assets_1_dream_illustration_girl, 01_consistent_media_generation_on_serverless_gpus_assets_1_dream_illustration_starry_sky, 01_consistent_media_generation_on_serverless_gpus_assets_1_dream_illustration_winter_snow [INFERRED 0.85]
- **Holiday gift-opening moment** — 01_consistent_media_generation_on_serverless_gpus_assets_2_christmas_gift_girl, 01_consistent_media_generation_on_serverless_gpus_assets_2_christmas_gift_telescope, 01_consistent_media_generation_on_serverless_gpus_assets_2_christmas_gift_christmas_tree, 01_consistent_media_generation_on_serverless_gpus_assets_2_christmas_gift_gifts [EXTRACTED 0.95]
- **Winter holiday scene composition** — 01_consistent_media_generation_on_serverless_gpus_assets_example_runs_h100_k01_illustration_christmas_tree, 01_consistent_media_generation_on_serverless_gpus_assets_example_runs_h100_k01_illustration_gift_present, 01_consistent_media_generation_on_serverless_gpus_assets_example_runs_h100_k01_illustration_snow [INFERRED 0.75]
- **Capstone requirements components** — images_capstone_requirements_agent_with_2_plus_tools, images_capstone_requirements_async_gpu_workload, images_capstone_requirements_assets_in_object_storage, images_capstone_requirements_eval_suite, images_capstone_requirements_tracing, images_capstone_requirements_slo, images_capstone_requirements_cost_report, images_capstone_requirements_killed_run_resumes [EXTRACTED 0.75]
- **Submission workflow** — images_capstone_requirements_proposal_module_1, images_capstone_requirements_brief_module_4, images_capstone_requirements_submit, images_capstone_requirements_peer_review [EXTRACTED 0.75]
- **Agent runs generative media pipeline** — images_course_cover_agent, images_course_cover_image_generation, images_course_cover_voice_generation, images_course_cover_video_generation [EXTRACTED 0.75]
- **Capstone lifecycle** — images_dates_2026_module_1_capstone_proposal, images_dates_2026_module_4_capstone_brief, images_dates_2026_capstone_due_peer_review [INFERRED 0.75]
- **Agent loop steps** — images_diagram_agent_gpu_tools_planner, images_diagram_agent_gpu_tools_generator, images_diagram_agent_gpu_tools_reviewer [EXTRACTED 1.00]
- **MCP typed GPU tools** — images_diagram_agent_gpu_tools_image_model, images_diagram_agent_gpu_tools_voice_model_tts, images_diagram_agent_gpu_tools_video_model, images_diagram_agent_gpu_tools_speech_to_text [EXTRACTED 1.00]
- **Course structure: Welcome + 4 modules + capstone** — images_diagram_course_roadmap_welcome_session, images_diagram_course_roadmap_module_1, images_diagram_course_roadmap_module_2, images_diagram_course_roadmap_module_3, images_diagram_course_roadmap_module_4, images_diagram_course_roadmap_capstone [EXTRACTED 0.95]
- **Evals trio (system, agent, media)** — images_diagram_evals_tracing_slo_evals_system, images_diagram_evals_tracing_slo_evals_agent, images_diagram_evals_tracing_slo_evals_media [EXTRACTED 1.00]
- **Course project modules form the Personalized Media Factory** — images_diagram_media_factory_gpu_models, images_diagram_media_factory_agent_llm, images_diagram_media_factory_scale, images_diagram_media_factory_check [INFERRED 0.75]
- **Nebius Academy Brand Identity** — images_logos_nebius_academy_logo_light, images_logos_nebius_academy_logo_light_nebius, images_logos_nebius_academy_logo_light_nebius_academy [INFERRED 0.75]
- **Nebius logo lockup** — images_logos_nebius_logo_color, images_logos_nebius_logo_color_wordmark, images_logos_nebius_logo_color_rounded_rectangle [INFERRED 0.75]
- **Module 2 topic chips** — images_module_2_cover_multi_agent_media_workflows, images_module_2_cover_agent_loop_from_scratch, images_module_2_cover_gpu_models_as_typed_tools_over_mcp, images_module_2_cover_long_running_tools, images_module_2_cover_planner_generator_reviewer [EXTRACTED 1.00]
- **Module 3 scaling approach features** — images_module_3_cover_fan_out_on_spot_gpus, images_module_3_cover_per_item_checkpoints, images_module_3_cover_breaking_the_pipeline_on_purpose, images_module_3_cover_budget_aware_agents, images_module_3_cover_quality_vs_cost [INFERRED 0.75]
- **Module 4 topic chips** — images_module_4_cover_evals_tracing_and_slos, images_module_4_cover_system_agent_and_media_evals, images_module_4_cover_multimodal_judges, images_module_4_cover_cost_and_time_per_step, images_module_4_cover_slo_dashboard_and_alert [INFERRED 0.75]
- **Course curriculum (4 modules)** — images_social_square_2026_make_it_work, images_social_square_2026_make_it_intelligent, images_social_square_2026_make_it_scale, images_social_square_2026_make_it_production_ready [EXTRACTED 1.00]
- **Santa cards pipeline (6 steps)** — 01_consistent_media_generation_on_serverless_gpus_04_serving_vs_batch_step_text, 01_consistent_media_generation_on_serverless_gpus_04_serving_vs_batch_step_illustration, 01_consistent_media_generation_on_serverless_gpus_04_serving_vs_batch_step_card, 01_consistent_media_generation_on_serverless_gpus_04_serving_vs_batch_step_clip, 01_consistent_media_generation_on_serverless_gpus_04_serving_vs_batch_step_greeting, 01_consistent_media_generation_on_serverless_gpus_04_serving_vs_batch_step_mix [EXTRACTED 1.00]
- **Review-and-retry loop (agent, judge, gate)** — 02_multi_agent_media_workflows_02_agent_media_agent, 02_multi_agent_media_workflows_04_judge_loop_image_judge, 02_multi_agent_media_workflows_04_judge_loop_gate [EXTRACTED 1.00]
- **Cost optimization configuration (records per Job, model load sharing, quality bar)** — 03_batch_media_generation_at_scale_parallel_jobs, 03_batch_media_generation_at_scale_cost_per_usable_output [INFERRED 0.75]
- **Run folder contract (spec, result, run folder)** — mf_spec_json, mf_result_json, mf_run_folder [INFERRED 0.75]
- **Media generation data plane (image, speech, video)** — mf_role_image, mf_role_speech, mf_role_video [INFERRED 0.85]
- **Async recovery and cost accounting (ticket, budget, cost model)** — mf_ticket, mf_budget, mf_cost_model [INFERRED 0.75]

## Communities (134 total, 20 thin omitted)

### Community 0 - "MediaFactory Application Config"
Cohesion: 0.05
Nodes (22): Size, ApplicationConfig, ApplicationError, AudioConstraint, ConstraintsSpec, CopyFieldSpec, CopySchema, ImageConstraint (+14 more)

### Community 1 - "Course Homework and Capstone"
Cohesion: 0.06
Nodes (64): Capstone peer-review rubric (8 areas), Homework 1: GPU Media Worker, Homework 2: Media Agent, Homework 3: Factory Scale Challenge, Capstone: Production Multimodal Agent, Capstone Project: Production Multimodal Agent (2026 cohort page), 2026 Cohort — Schedule and Homework, Personalized Media Factory README (+56 more)

### Community 2 - "Budget and Marginal Cost"
Cohesion: 0.07
Nodes (19): BudgetExceeded, marginal_cost_usd(), EventLogger, InputImage, Pricing, ApplicationBundle, Brief, build_brief() (+11 more)

### Community 3 - "MediaFactory Application Template"
Cohesion: 0.04
Nodes (45): motion, music, negative, visual, voice, constraints, image, pass_rate_floor (+37 more)

### Community 4 - "Core Contracts and Tracing"
Cohesion: 0.10
Nodes (15): AssetMeta, CheckReport, CostReport, DeterministicCheck, Measurements, ModelRef, SpeechCheck, build_check_report() (+7 more)

### Community 5 - "Module 1 Cost Models"
Cohesion: 0.08
Nodes (16): calculate_cost(), api_price_per_clip(), breakeven_chart(), card_cost(), card_times(), clip_cost(), cost_vs_n_chart(), model_loads() (+8 more)

### Community 6 - "Module 2 Agent Utilities"
Cohesion: 0.08
Nodes (11): lesson_model(), NamedCallback, show_gallery(), token_factory_model(), base64_decode(), generate_random_filename(), ImageGenerator, save_image() (+3 more)

### Community 7 - "Result Reports and Storage"
Cohesion: 0.11
Nodes (10): ResultError, ResultReport, ContentCache, staged_write(), BatchWorkerResult, _execute_spec(), require_real_local_runtime(), run_batch_specs() (+2 more)

### Community 8 - "CLI and Fine-tuning Jobs"
Cohesion: 0.09
Nodes (14): finetune_submit(), worker(), LoraAdapter, DeadLetterEntry, write_dead_letters(), build_job_request(), JobRequest, load_batch_specs() (+6 more)

### Community 9 - "Tech Stack Diagram"
Cohesion: 0.06
Nodes (33): Agents and tools, Chatterbox TTS, ComfyUI, DevLabs with JupyterLab, FastAPI, FLUX-class, GPU compute, Gradio (+25 more)

### Community 10 - "MediaFactory Worker Adapters"
Cohesion: 0.13
Nodes (8): FakeAdapter, LoadedModel, make_fake_mp3(), make_fake_mp4(), make_fake_png(), DatasetItem, prepare_dataset(), PreparedDataset

### Community 11 - "Nebius Job Tickets"
Cohesion: 0.15
Nodes (9): deterministic_workload_name(), mark_ticket_completed(), mark_ticket_failed(), mark_ticket_submitted(), _now_iso(), reconcile_or_submit(), Ticket, write_intent_ticket() (+1 more)

### Community 12 - "Course Metadata Config"
Cohesion: 0.08
Nodes (24): cohorts, content, identifier, content_id, current_cohort, description, hashtag, instructors (+16 more)

### Community 13 - "Module 1 Homework Form"
Cohesion: 0.08
Nodes (23): content_id, due_at, form, faq_contribution, homework_url, learning_in_public_cap, time_spent_homework, time_spent_lectures (+15 more)

### Community 14 - "Cohort Curriculum Config"
Cohesion: 0.09
Nodes (22): content_id, course, curriculum, delivery, end_date, homework, module, source (+14 more)

### Community 15 - "Consistency Kinds and Models"
Cohesion: 0.13
Nodes (22): Identity (consistency kind), Voice consistency (consistency kind), ACE-Step 1.5 (text-to-music model), Chatterbox (text-to-speech model), H100 GPU (80 GB VRAM), L40S GPU (48 GB VRAM), Kokoro-82M (text-to-speech model), Apache-2.0 licence (+14 more)

### Community 16 - "Module 1 Batch Inference"
Cohesion: 0.12
Nodes (5): card_seconds(), free_gpu(), load_voice(), speak(), staged()

### Community 17 - "MediaFactory Offline Tests"
Cohesion: 0.13
Nodes (8): test_ac1_zero_code_application_swap(), test_ac2_single_model_load_per_batch_worker(), test_ac4_zero_regeneration_resume(), test_ac5_content_addressed_cache_invalidation(), test_cli_dry_run_and_doctor(), test_fr02_dead_letters_do_not_abort_valid_records(), test_fr03_closed_schema_rejects_typos_and_bad_paths(), test_fr05_template_placeholder_validation()

### Community 18 - "Module 2 GPU Utilities"
Cohesion: 0.14
Nodes (9): add_cost(), agent_endpoint_states(), agent_endpoints(), delete_agent_endpoints(), delete_unfinished_jobs(), job_state(), nebius(), print_costs() (+1 more)

### Community 19 - "Module 2 Homework Form"
Cohesion: 0.10
Nodes (20): content_id, due_at, form, faq_contribution, homework_url, learning_in_public_cap, time_spent_homework, time_spent_lectures (+12 more)

### Community 20 - "Module 3 Homework Form"
Cohesion: 0.10
Nodes (20): content_id, due_at, form, faq_contribution, homework_url, learning_in_public_cap, time_spent_homework, time_spent_lectures (+12 more)

### Community 22 - "Module 1 Shared Helpers"
Cohesion: 0.13
Nodes (7): asset_record(), load_dotenv(), request(), save_dotenv(), setup_endpoint(), wait_ready(), write_json()

### Community 23 - "Disk Storage Backend"
Cohesion: 0.13
Nodes (3): DiskStorage, MemoryStorage, StorageError

### Community 24 - "What Consistent Means"
Cohesion: 0.12
Nodes (19): Lesson 01b: What "Consistent" Means, Cross-asset consistency (consistency kind), Reproducibility (consistency kind), Temporal consistency (consistency kind), Lesson 01: Landscape - Modalities and Model Families, Seed, Image-to-video (task), Lesson 02: First Media Generation in a Few Minutes (+11 more)

### Community 25 - "Models Concepts"
Cohesion: 0.13
Nodes (5): ImageEditSpec, ImageSpec, MusicSpec, SpeechSpec, VideoSpec

### Community 26 - "Lora Config"
Cohesion: 0.11
Nodes (18): alpha, base_model, batch_size, compute, platform, preemptible, preset, timeout_min (+10 more)

### Community 27 - "Capstone Requirements"
Cohesion: 0.11
Nodes (18): An agent with 2+ tools, Assets in object storage, An async GPU workload, Capstone Project, A cost report, An eval suite, At least two GPU media models, A killed run resumes without redoing finished work (+10 more)

### Community 28 - "Cost Concepts"
Cohesion: 0.15
Nodes (8): cost_basis(), default_platform(), default_preset(), fixed_overhead_usd(), hourly_rate(), parse_preset(), Rate, token_cost_usd()

### Community 29 - "Ops Concepts"
Cohesion: 0.16
Nodes (7): CheckResult, run_doctor_checks(), run_teardown(), TeardownReport, load_application(), load_records(), RecordLoadResult

### Community 30 - "03 Gpu Tools"
Cohesion: 0.14
Nodes (15): Step 4: Clip (Wan2.2-I2V-A14B image-to-video), Lesson 2.3: Starting and Stopping GPUs from the Agent, code/agent_utils.py (2.2 model with fallbacks, tool-call logger, image gallery), generate_keyframe_options (agent tool for Sana Job), code/gpu_utils.py (finds and deletes agent-... Endpoints and unfinished Jobs), code/job_gen.py (script the Job runs to make keyframe options), nebius-serverless (Python library for Serverless Endpoints and Jobs), start_endpoint (agent tool to start a Sana Endpoint) (+7 more)

### Community 31 - "Image Concepts"
Cohesion: 0.15
Nodes (5): cached_image(), image_comparison(), ImageGenerator, _parse_size(), request_id()

### Community 32 - "Share Card"
Cohesion: 0.20
Nodes (7): _fit_headline(), _font(), _hgradient(), _lerp(), _rgb(), share_card(), _wrap()

### Community 33 - "Cli Concepts"
Cohesion: 0.18
Nodes (6): batch(), doctor(), finetune_prepare(), finetune_status(), _resolve_mode(), teardown()

### Community 34 - "Course Cover 2026"
Cohesion: 0.13
Nodes (15): Agent, Chatterbox, Cost per asset, Production AI Agents for Generative Media, DataTalks.Club, FLUX, Image, Kokoro (+7 more)

### Community 35 - "Social Preview"
Cohesion: 0.13
Nodes (15): Agent, Chatterbox, DataTalks.Club, FLUX, Image, Kokoro, Nebius, Nebius Academy (+7 more)

### Community 36 - "Batch Inference"
Cohesion: 0.15
Nodes (6): CardText, KidProfile, load_kids(), pick_music(), read_card(), write_text()

### Community 37 - "Batch Inference"
Cohesion: 0.22
Nodes (6): gpu_name(), load_model(), log(), progress(), run(), Step

### Community 38 - "Config Concepts"
Cohesion: 0.20
Nodes (5): run(), ConfigError, _env(), Settings, test_ac7_module4_run_folder_and_hw3_200_records()

### Community 39 - "Dates 2026"
Cohesion: 0.23
Nodes (14): Applications close, Capstone due then peer review, Course launch stream, DataTalks.Club, First Cohort 2026, Key dates, Module 0: Welcome session and pre-course Q&A, Module 1: capstone proposal homework (+6 more)

### Community 40 - "Diagram Agent Gpu Tools"
Cohesion: 0.18
Nodes (14): Agent loop, Endpoints, Generator, Image model, Jobs, MCP tools, Nebius Serverless AI, Nebius Token Factory (+6 more)

### Community 41 - "02 Agent"
Cohesion: 0.17
Nodes (13): Lesson 2.1: Environment Preparation, code/gen.py (ImageGenerator and VideoGenerator classes), ImageGenerator.generate_image_tool, VideoGenerator.generate_video_tool, Lesson 2.2: Creating the Media Agent, zai-org/GLM-5.3-Flash (LLM model), media_agent (PydanticAI agent), NamedCallback (tool-call logger) (+5 more)

### Community 43 - "Module 3 Cover"
Cohesion: 0.26
Nodes (13): Batch Media Generation at Scale, Breaking the pipeline on purpose, Budget-aware agents, Module 3 Cover: Batch Media Generation at Scale, DataTalks.Club, DTC, Fan-out on spot GPUs, Homework 3: Factory Scale Challenge (+5 more)

### Community 44 - "05 Measuring Costs"
Cohesion: 0.17
Nodes (12): Lesson 05: Measuring Startup, Load and Generation Costs, Breakeven N = ceil(F / (p − c)), Projected cost per card = F/N + c, code/costs.py (cost helpers and charts), fal Wan 2.2 A14B image-to-video API, assets/example_runs/h100.json (H100 run metrics), assets/example_runs/h200.json (H200 run metrics), code/nb-measuring-costs.ipynb (cost notebook) (+4 more)

### Community 46 - "Models Concepts"
Cohesion: 0.17
Nodes (12): policy, estimate_audio_seconds, estimate_image_seconds, estimate_speech_seconds, estimate_video_seconds, gate_speech_on_image_pass, gate_video_on_image_pass, max_image_attempts (+4 more)

### Community 47 - "Module 4 Cover"
Cohesion: 0.17
Nodes (12): Capstone brief, Cost and time per step, Module 4 cover slide, DataTalks.Club, Evals, Tracing and SLOs, Make it production-ready, Module 4, Multimodal judges (+4 more)

### Community 48 - "05 Measuring Costs 02"
Cohesion: 0.31
Nodes (11): Cards per run N (log scale), Clip generation twice as fast, Clip weights cached (best case: clip load time set to zero), Projected USD per card, Cost per card vs batch size chart, Current worker, N=10: $0.26, N=1: $1.72 (+3 more)

### Community 49 - "01 Evaluating Media Quality"
Cohesion: 0.24
Nodes (11): Review (typed verdict: PASS or RETRY), Lesson 4.1: Evaluating Media Quality, Golden set (fixed briefs with human labels), Style check (does this match the reference style?), Lesson 4.2: Fine-Tuning for Consistent Style (Optional), LoRA (fine-tuning for consistent style), Regression gate (pass/fail for tuned model), Lesson 4.3: Tracing Runs with MLflow (+3 more)

### Community 50 - "Mediagen Capstone"
Cohesion: 0.18
Nodes (10): criteria, id, options, title, type, description, points, text (+2 more)

### Community 51 - "Application Concepts"
Cohesion: 0.18
Nodes (11): constraints, image, pass_rate_floor, record_budget_usd, run_budget_usd, speech, guidance, height (+3 more)

### Community 52 - "Models Concepts"
Cohesion: 0.22
Nodes (10): video, profiles, l40s, roles, video, adapter, model, model_revision (+2 more)

### Community 53 - "Models Concepts"
Cohesion: 0.20
Nodes (11): options, adapter, api_key_env, base_url, model, options, price_in_per_1m_usd, price_out_per_1m_usd (+3 more)

### Community 54 - "Config Concepts"
Cohesion: 0.27
Nodes (6): ComputeSpec, JobDefaultsSpec, ModelsFile, PolicySpec, RoleConfig, RoleSpec

### Community 55 - "Module 1 Cover"
Cohesion: 0.18
Nodes (11): Consistent Media Generation on Serverless GPUs, Module 1 Cover Image, DataTalks.Club (DTC), Fitting VRAM, Homework 1: GPU Media Worker, Media model landscape, Module 1: Make it work, NEBIUS (+3 more)

### Community 56 - "03-Batch-Media-Generation-At-Scale Readme"
Cohesion: 0.27
Nodes (10): Lesson 3.1: Batch Generation with Serverless Jobs, Lesson 3.2: Spot GPUs and Surviving Interruptions, Lesson 3.3: Reducing Media Generation Costs, Lesson 3.4: Keeping Batch Runs Within Limits, examples/mediafactory/data/kids_10.csv (first 10 rows), examples/mediafactory/data/kids.csv (200 records), Parallel Jobs (splitting a batch across multiple Jobs), Spot GPU preemption (interruption) (+2 more)

### Community 57 - "Application Concepts"
Cohesion: 0.20
Nodes (10): motion, music, negative, visual, voice, cinematic, styles, column (+2 more)

### Community 58 - "Application Concepts"
Cohesion: 0.20
Nodes (10): max_words, min_length, copy_schema, fields, type, copy, image_prompt, max_words (+2 more)

### Community 59 - "Application Concepts"
Cohesion: 0.20
Nodes (10): copy_schema, fields, image_prompt, speech_text, max_words, min_length, type, max_words (+2 more)

### Community 60 - "Application Concepts"
Cohesion: 0.20
Nodes (10): motion, music, negative, visual, voice, playful, styles, column (+2 more)

### Community 61 - "Course Cover"
Cohesion: 0.27
Nodes (10): Agent (plans · writes · checks), Chatterbox model, FLUX model, Image generation (Qwen-Image · FLUX · Sana), Kokoro model, Qwen-Image model, Sana model, Video generation (Wan) (+2 more)

### Community 62 - "Diagram Batch Scale"
Cohesion: 0.27
Nodes (10): Checkpoints - every item records its state (#0001 done, #0002 done, #0003 running, #0004 failed -> retry, #0005 queued), Cost report - cost per asset, quality vs cost for a budget-aware agent, Fan-out, Kill the run on purpose - resumes from checkpoints and skips items already done, Object storage - one result per item, written once, Records - 1,000 briefs in, one asset each, Spot GPU preempted - items go back to the queue, Spot GPU worker 1 - generates assets in parallel (+2 more)

### Community 63 - "Module 0 Cover"
Cohesion: 0.22
Nodes (10): Module 0 Cover Slide, DataTalks.Club, Module 0, Nebius, Real projects from Nebius customers and partners, Start here, The factory end to end, Welcome (+2 more)

### Community 64 - "Module 2 Cover"
Cohesion: 0.22
Nodes (10): Module 2 cover image, The agent loop from scratch, DataTalks.Club, GPU models as typed tools over MCP, Homework 2: Media Agent, Long-running tools, Make it intelligent, Multi-Agent Media Workflows (+2 more)

### Community 65 - "05 Measuring Costs 03"
Cohesion: 0.39
Nodes (9): API, API: $0.2025 per clip, From how many clips does self-hosting beat the API? chart, at N = 1: $1.60 regular, $0.74 spot per clip (off the chart), Regular breakeven at 15 clips ($0.196 per clip), Self-hosted H100, regular price ($4.50/h), Self-hosted H100, spot price ($2.07/h), Self-hosting (+1 more)

### Community 66 - "Module Concepts"
Cohesion: 0.22
Nodes (8): content_id, schema_version, summary, title, units, content_id, path, title

### Community 67 - "Job Gen"
Cohesion: 0.36
Nodes (4): log(), main(), make_images(), now()

### Community 68 - "Module Concepts"
Cohesion: 0.22
Nodes (8): content_id, schema_version, summary, title, units, content_id, path, title

### Community 69 - "Module Concepts"
Cohesion: 0.22
Nodes (8): content_id, schema_version, summary, title, units, content_id, path, title

### Community 70 - "Module Concepts"
Cohesion: 0.22
Nodes (8): content_id, schema_version, summary, title, units, content_id, path, title

### Community 71 - "Application Concepts"
Cohesion: 0.22
Nodes (9): constraints, image, pass_rate_floor, record_budget_usd, run_budget_usd, guidance, height, steps (+1 more)

### Community 72 - "Models Concepts"
Cohesion: 0.22
Nodes (9): job, disk_gb, hf_home, image, mount_path, platform, preemptible, preset (+1 more)

### Community 73 - "Models Concepts"
Cohesion: 0.22
Nodes (9): duration_s, voice, speech, adapter, model, model_revision, options, token_env (+1 more)

### Community 74 - "Social Square 2026"
Cohesion: 0.22
Nodes (9): DataTalks.Club, GPU credits for applicants, Make it intelligent, Make it production-ready, Make it scale, Make it work, NEBIUS, Free, open source (MIT) (+1 more)

### Community 75 - "05 Measuring Costs 04"
Cohesion: 0.46
Nodes (8): Cheapest GPU Changes at Spot Prices, NVIDIA H100 GPU, NVIDIA H200 GPU, Marginal USD per Card, Regular Price, NVIDIA RTX PRO 6000 GPU, Spot Price, GPU Spot vs Regular Price Comparison Chart

### Community 76 - "Batch Inference"
Cohesion: 0.25
Nodes (3): draw_illustration(), load_image_model(), render_card()

### Community 79 - "Application Concepts"
Cohesion: 0.25
Nodes (8): video, duration_s, fps, frames, guidance, height, steps, width

### Community 80 - "Application Concepts"
Cohesion: 0.25
Nodes (8): video, duration_s, fps, frames, guidance, height, steps, width

### Community 81 - "Application Concepts"
Cohesion: 0.25
Nodes (8): n, seed, stages, from, gate_on_image_pass, judge, name, sample

### Community 82 - "Models Concepts"
Cohesion: 0.32
Nodes (8): options, options, fps, frames, guidance, size, steps, options

### Community 83 - "Course Cover"
Cohesion: 0.32
Nodes (8): Production AI Agents for Generative Media course, DataTalks.Club, Free course badge, NEBIUS, NEBIUS ACADEMY, Open source · MIT badge, Project-based badge, serverless GPUs

### Community 84 - "04 Serving Vs Batch"
Cohesion: 0.33
Nodes (7): Lesson 04: Serving vs Batch Inference, Batch inference (offline inference), code/batch_inference.py (Santa cards pipeline), Nebius Serverless Job, metrics_batch.json (run metrics), code/nb-santa-cards.ipynb (Santa cards notebook), Serving (online/real-time inference)

### Community 85 - "H100 K01 Clip"
Cohesion: 0.33
Nodes (7): Christmas trees, Wrapped gift presents, Fantasy illustration style, H100 k01 clip example run image, Starry night sky, Snow, Golden telescope on tripod

### Community 86 - "H100 K01 Illustration"
Cohesion: 0.33
Nodes (7): Christmas trees, Wrapped gift presents, Fantasy illustration style, H100 k01 illustration example run image, Starry night sky, Snow, Golden telescope on tripod

### Community 87 - "Batch Inference"
Cohesion: 0.29
Nodes (3): mix(), s3(), test_fr04_import_isolation_no_torch_or_diffusers()

### Community 88 - "Application Concepts"
Cohesion: 0.29
Nodes (6): name, records, path, required, task, version

### Community 89 - "Rubric Concepts"
Cohesion: 0.29
Nodes (6): criteria, id, text, pass_score, rubric_version, weak_score

### Community 90 - "Application Concepts"
Cohesion: 0.29
Nodes (6): name, records, path, required, task, version

### Community 91 - "Rubric Concepts"
Cohesion: 0.29
Nodes (6): criteria, id, text, pass_score, rubric_version, weak_score

### Community 92 - "Rubric Concepts"
Cohesion: 0.29
Nodes (6): criteria, id, text, pass_score, rubric_version, weak_score

### Community 93 - "Models Concepts"
Cohesion: 0.29
Nodes (7): adapter, api_key_env, base_url, model, price_in_per_1m_usd, price_out_per_1m_usd, judge

### Community 94 - "Nebius Logo Color"
Cohesion: 0.43
Nodes (7): Nebius Logo (color SVG), Adobe Illustrator 29.0.1, Dark blue #052b42, Lime green #e0ff4f, NEBIUS, Lime green rounded rectangle background, NEBIUS wordmark

### Community 95 - "05 Measuring Costs 01"
Cohesion: 0.60
Nodes (6): Where does the time of one run go?, Generation time (median seconds per card), Kokoro, Model loading time (seconds per run, paid once), Sana, Wan2.2 I2V

### Community 96 - "1 Dream Illustration"
Cohesion: 0.40
Nodes (6): Dreamy magical atmosphere, Girl with curly red hair, Dream Illustration (1_dream_illustration.webp), Starry night sky, Watercolor illustration style, Snowy winter landscape

### Community 97 - "2 Christmas Gift"
Cohesion: 0.53
Nodes (6): Christmas Scene Illustration, Decorated Christmas tree, Wrapped Christmas gifts under tree, Red-haired girl in yellow coat and blue scarf, Brass telescope, Watercolor illustration style

### Community 98 - "2B Gift Under Stars"
Cohesion: 0.33
Nodes (6): Girl with red curly hair, Gift Under Stars illustration, Night sky, Snow-covered ground, Stars in night sky, Brass telescope

### Community 99 - "02 First Image"
Cohesion: 0.47
Nodes (6): Snow-Covered Christmas Tree with Star, Wrapped Gift Box with Bow, 02-first-image.png — Winter Telescope Night Scene, Snowy Ground, Starry Night Sky with Swirling Galaxy, Golden Telescope on Tripod

### Community 100 - "Application Concepts"
Cohesion: 0.33
Nodes (6): warm, motion, music, negative, visual, voice

### Community 101 - "Models Concepts"
Cohesion: 0.33
Nodes (6): adapter, model, model_revision, token_env, url_env, audio

### Community 102 - "Models Concepts"
Cohesion: 0.53
Nodes (6): compute, platform, preset, compute, compute, compute

### Community 103 - "Models Concepts"
Cohesion: 0.33
Nodes (6): adapter, model, model_revision, token_env, url_env, image

### Community 104 - "Diagram Course Roadmap"
Cohesion: 0.40
Nodes (6): Capstone: multimodal agent with 2+ GPU media models, Module 1: Consistent Media Generation on Serverless GPUs, Module 2: Multi-Agent Media Workflows, Module 3: Batch Media Generation at Scale, Module 4: Evals, Tracing and SLOs, Welcome session (Module 0)

### Community 105 - "Diagram Media Factory"
Cohesion: 0.40
Nodes (6): Agent (LLM), Asset, Brief, Check, GPU models, Scale: 1 → 1,000+ records

### Community 108 - "2B Gift Under Stars"
Cohesion: 0.60
Nodes (5): Gift Under Stars illustration, Curly-haired girl in yellow coat and blue scarf, Snowy winter landscape, Starry night sky with glowing stars, Brass telescope

### Community 109 - "Application Concepts"
Cohesion: 0.40
Nodes (5): stages, from, gate_on_image_pass, judge, name

### Community 110 - "Partners Dark"
Cohesion: 0.50
Nodes (5): DataTalks.Club, DTC, Nebius, Nebius Academy, Partners Dark

### Community 111 - "Application Concepts"
Cohesion: 0.50
Nodes (4): motion_prompt, max_words, min_length, type

### Community 112 - "Application Concepts"
Cohesion: 0.50
Nodes (4): max_words, min_length, type, copy

### Community 113 - "Application Concepts"
Cohesion: 0.50
Nodes (4): motion_prompt, max_words, min_length, type

### Community 114 - "Capstone Requirements"
Cohesion: 0.50
Nodes (4): Brief · Module 4, Peer review, Proposal · Module 1, Submit

### Community 115 - "Partners Light"
Cohesion: 0.67
Nodes (3): DataTalks.Club, NEBIUS, NEBIUS ACADEMY

### Community 116 - "02 First Image"
Cohesion: 0.67
Nodes (3): Christmas night scene with golden telescope on tripod, snow-covered trees and gift boxes under a starry sky, Christmas holiday visual theme, Consistent media generation on serverless GPUs

### Community 117 - "Diagram Evals Tracing Slo"
Cohesion: 0.67
Nodes (3): Alert, Dashboard, SLO

### Community 118 - "Diagram Evals Tracing Slo"
Cohesion: 0.67
Nodes (3): Agent eval, Media eval, System eval

### Community 119 - "Diagram Evals Tracing Slo"
Cohesion: 1.00
Nodes (3): Generate image trace step, Trace: cost and time per step, Regenerate image trace step

### Community 120 - "Nebius Academy Logo Light"
Cohesion: 1.00
Nodes (3): Nebius Academy Logo (Light Variant), Nebius, Nebius Academy

## Knowledge Gaps
- **257 isolated node(s):** `production-ai-agents-for-media-generation`, `Consistent media generation on serverless GPUs`, `Christmas holiday visual theme`, `Cards per run N (log scale)`, `N=1: $1.72` (+252 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 891 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **20 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `MemoryStorage` connect `Disk Storage Backend` to `Core Contracts and Tracing`?**
  _High betweenness centrality (0.007) - this node is a cross-community bridge._
- **Are the 16 inferred relationships involving `GenerationSpec` (e.g. with `worker()` and `ResultReport`) actually correct?**
  _`GenerationSpec` has 16 INFERRED edges - model-reasoned connections that need verification._
- **What connects `production-ai-agents-for-media-generation`, `Consistent media generation on serverless GPUs`, `Christmas holiday visual theme` to the rest of the system?**
  _257 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `MediaFactory Application Config` be split into smaller, more focused modules?**
  _Cohesion score 0.05432692307692308 - nodes in this community are weakly interconnected._
- **Why does `EventLogger` connect `Budget and Marginal Cost` to `Core Contracts and Tracing`, `Config Concepts`, `Result Reports and Storage`, `CLI and Fine-tuning Jobs`, `Cost Concepts`, `Events Concepts`?**
  _High betweenness centrality (0.006) - this node is a cross-community bridge._
- **Are the 15 inferred relationships involving `run_batch()` (e.g. with `Settings` and `.estimate_role_seconds()`) actually correct?**
  _`run_batch()` has 15 INFERRED edges - model-reasoned connections that need verification._
- **Should `Course Homework and Capstone` be split into smaller, more focused modules?**
  _Cohesion score 0.05952380952380952 - nodes in this community are weakly interconnected._