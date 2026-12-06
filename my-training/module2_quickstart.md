# Module 2 Quick-Start: Multi-Agent Media Workflows

## 🎯 Module 2 Goal
Build a **Media Agent** using PydanticAI that can autonomously generate, judge, and iterate on media assets — starting from your HW1 idea (Leo's ten little journeys with Sana).

## 📋 Module 2 Core Concepts

### 2.1 Agentic Workflow Patterns
| Pattern | Description | When to Use |
|---|---|---|
| **ReAct (Reason + Act)** | Agent thinks, then takes action, observes result, repeats | Complex tasks requiring multiple steps & decisions |
| **Tool Use** | Agent calls external tools (GPU models, APIs, databases) | When you need to offload computation to specialized services |
| **Judge Loop** | Agent generates → judge evaluates → agent iterates or moves on | Quality control + automated evaluation (Homework 2 + Module 4) |
| **Parallel Execution** | Multiple agents/workers run simultaneously | Scale production (Module 3 batch processing) |

### 2.2 MediaAgent Architecture (PydanticAI)
```
┌─────────────────────────────────────────────────────────────┐
│                    YOUR LAPTOP / Nebius                     │
│                                                                 │
│  ╔══════════════════════════════════════════════════════════════════╗ │
│  ║  PydanticAI Agent (Python)                                  ║ │
│  ║  - Large Language Model as the "brain"                      ║ │
│  ║  - Structured outputs via Pydantic models                   ║ │
│  ║  - Built-in tool calling & function calling                 ║ │ │
│  ║  - Memory of conversation history                           ║ │ │
│  ╚══════════════════════════════════════════════════════════════════╝ │ │
│                                                                 │ │
│  ╔═════════════════════════════════════════════════════════════════╗ │ │
│  ║  Media Tools (GPU models, APIs, Storage)                    ║ │ │
│  ║  ── Sana (text-to-image)                                    ║ │ │
│  ║  ── Qwen-Image-Edit (image editing)                         ║ │ │
│  ║  ── Kokoro (text-to-speech)                                 ║ │ │
│  ║  ── Wan2.2 (image-to-video)                                 ║ │ │
│  ║  ── fal API (per-call alternative)                          ║ │ │
│  ║  ── Object Storage (bucket for assets)                      ║ │ │
│  ╚═════════════════════════════════════════════════════════════════╝ │ │
│                                                                 │ │
│  ╔═════════════════════════════════════════════════════════════════╗ │ │
│  ║  Judge Loop (automated evaluation)                          ║ │ │
│  ║  - Scores quality, consistency, adherence to brief        ║ │ │
│  ║  - Returns Pydantic-structured feedback                     ║ │ │
│  ║  - Triggers re-generation if score below threshold         ║ │ │
│  ╚═════════════════════════════════════════════════════════════════╝ │ │
└─────────────────────────────────────────────────────────────┘
```

### 2.3 Key PydanticAI Concepts
- **`Agent`**: The main entry point — receives prompt, returns structured output
- **`Tool`**: Functions the agent can call (e.g., `generate_image()`, `evaluate_quality()`)
- **`Retries`**: Automatic retry on failure with exponential backoff
- **`Memory`**: Conversation history maintained across turns
- **`Structured Outputs`**: Pydantic models ensure consistent JSON output

### 2.4 HW2: Media Agent on HW1 Idea
**Your task:** Build a PydanticAI agent that:
1. Takes your HW1 idea ("Leo's ten little journeys")
2. Generates assets using Sana (text-to-image)
3. Optionally edits for consistency using Qwen-Image-Edit-2511
4. Runs a **judge loop** that evaluates:
   - Subject consistency (is it still Leo?)
   - Style compliance (watercolor, no text, warm golden light)
   - Technical quality (no artifacts, correct resolution)
5. Iterates or moves to next scene based on judge score

**HW2 Deliverables:**
- PydanticAI agent script (agent.py or similar)
- Judge criteria & scoring function
- Judge loop that processes all 10 scenes
- Trace log of generation + evaluation for each scene
- Submission confirmation (both HW1 and HW2)

### 2.5 Agentic Skills You'll Develop
| Skill | What You'll Learn | Real-World Equivalent |
|---|---|---|
| **Prompt Engineering for Agents** | Design prompts that lead agents to take correct tool actions | AI product prompt design |
| **Tool Integration** | Wrap GPU model calls (Sana, Kokoro, Wan2.2) as PydanticAI tools | LLM-powered automation |
| **Judge Loop Design** | Build automated quality gates that decide "good enough" vs "retry" | RAG systems, automated QA |
| **State Management** | Track which scenes are done, which need retry, overall progress | Production workflow orchestration |
| **Error Handling** | Graceful degradation when models fail or timeout | Robust production systems |

### 2.6 Module 2 Timeline
| Day | Gate | Exit Proof |
|---|---|---|
| Mon 14 – Sun 20 Dec | Build Media Agent + judge loop | Agent script + judge criteria; HW2 trace log |
| Sun 20 Dec | Buffer + M1/M2 quiz | Tracker updated |
| Mon 21 – Sun 27 Dec | M3 / HW3 (due 21 Dec) | summary.json: 200 records, 10 spot Jobs, kill/resume |

### 2.7 Key Formulas & Patterns
**Judge Loop Decision Rule:**
```
if judge_score >= threshold:
    move to next scene
else:
    re-generate with revised prompt
    increment retry counter
    if retries > MAX: mark as FAILED
```

**Typical judge scores might include:**
- Subject consistency: 1-5 (how much does it look like Leo?)
- Style compliance: 1-5 (watercolor, no text, warm light)
- Technical quality: 1-5 (no artifacts, correct resolution)
- Overall: average of above, threshold ≥ 3 to accept

### 2.8 Quick Commands
```bash
# Install PydanticAI dependencies
uv pip install pydantic-ai pydantic[colorized]

# Basic agent structure
from pydantic_ai import Agent

agent = Agent(
    model='openai:gpt-4o',  # or your Nebius model
    system_prompt='You are a media generation agent',
    tools=[generate_sana_image, evaluate_quality]
)

result = agent.run_sync('Generate Leo scene 1: standing on snowy hill')
# result.data = {image_path, score, feedback}
```

### 2.9 Module 2 Key Takeaways
- [ ] **LLMs as agents:** The model is the "brain," tools are the "hands"
- [ ] **Structured outputs:** Pydantic models ensure consistent agent behavior
- [ ] **Judge loops are essential:** Automatic quality gates for production AI
- [ ] **Error budgets:** Decide how many retries before marking a scene failed
- [ ] **State tracking:** Know which scenes are done, which need work, overall progress
- [ ] **Cost-aware agents:** Judge can also consider cost (e.g., "is this good enough for the price we're paying?")
- [ ] **Agent != autonomous:** Always have human-in-the-loop for critical decisions

### 2.10 Module 2 Exam Focus
Make sure you can explain:
1. ReAct pattern: Reason → Act → Observe → Repeat
2. How PydanticAI structures agent outputs
3. Judge loop design: criteria, scoring, retry policy
4. Tool integration: wrapping GPU models as agent tools
5. State management in multi-step workflows
6. Cost-awareness in agent decisions
7. When to use agent vs. pure batch (Job) vs. pure serving (Endpoint)

---
*Quick-start generated as part of my-training module 2. Module 2 builds on HW1's Sana + Leo idea, adding PydanticAI agent + judge loop.*