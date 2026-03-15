# OpenClaw vs Hermes Agent — Feature Comparison

> What Hermes can do that OpenClaw can't. This is the basis for our demo showcase.

---

## ✅ Shared Capabilities (both do these)

| Feature | OpenClaw | Hermes |
|---------|----------|--------|
| Multi-platform messaging | Telegram, Discord, WhatsApp, Signal, iMessage, Mattermost | Telegram, Discord, Slack, WhatsApp, Signal |
| Skills system | ClawHub + manual SKILL.md | skills.sh, well-known, GitHub, LobeHub, ClawHub, OpenAI/Anthropic repos |
| Cron scheduling | ✅ | ✅ |
| Web search + extraction | ✅ (Brave API) | ✅ (Firecrawl + Brave) |
| Browser automation | ✅ (Chrome extension relay) | ✅ |
| Multi-agent / subagents | ✅ | ✅ |
| Memory (MEMORY.md / USER.md) | ✅ | ✅ |
| TTS output | ✅ (ElevenLabs) | ✅ (Edge, ElevenLabs, OpenAI) |
| MCP integration | ❌ | ✅ |

---

## 🆕 Hermes-Exclusive Features

### 1. 🎙️ Real-Time Voice Mode (CLI + Discord VC)

**OpenClaw:** TTS output only. No microphone input. No voice loop. No Discord voice channel support.

**Hermes:**
- CLI: Press `Ctrl+B` → speak → agent responds with streaming TTS, sentence by sentence
- Telegram/Discord: `/voice tts` makes the bot send voice bubbles for every reply
- **Discord VC:** Bot *joins a voice channel*, listens to users via Whisper STT, responds out loud in the VC
- Local STT (faster-whisper, no API key needed), Groq, or OpenAI Whisper

**Demo potential:** 🔥🔥🔥 — Live voice conversation in a Discord voice channel is a showstopper demo.

---

### 2. 🧠 Cross-Session Search (FTS5 + LLM summarization)

**OpenClaw:** Memory is in flat files (MEMORY.md, daily notes). No search across past sessions.

**Hermes:**
- Every session stored in SQLite with FTS5 full-text index
- `session_search` tool lets the agent find conversations from weeks ago
- Results summarised by Gemini Flash before being returned to context
- "Did we discuss deploying to Modal last week?" → agent finds it instantly

**Demo potential:** 🔥🔥 — "What did we talk about in January?" actually works.

---

### 3. 🤖 Agent-Created Skills (Procedural Memory)

**OpenClaw:** Skills are manually written by the human. Agent doesn't create or modify them.

**Hermes:**
- After any complex task (5+ tool calls), agent autonomously writes a skill capturing the workflow
- Uses `skill_manage` tool: `create`, `patch`, `edit`, `delete`, `write_file`
- Skills self-improve — agent patches them when it finds a better approach
- `patch` action is surgical (old_string → new_string), token-efficient

**Demo potential:** 🔥🔥 — "Watch the agent learn a workflow and write it down."

---

### 4. 🧬 RL Training Pipeline (Atropos + Tinker)

**OpenClaw:** No training integration. Pure inference only.

**Hermes:**
- Entire RL training loop accessible via `rl_*` tools from within the agent conversation
- `rl_list_environments` → `rl_select_environment` → `rl_edit_config` → `rl_start_training`
- Spawns 3 processes (Atropos API, Tinker trainer, environment) with one tool call
- `rl_check_status` polls WandB metrics: reward mean, percent correct, eval accuracy
- `rl_test_inference` validates an environment with 144 rollouts before committing to training
- GRPO with LoRA adapters, runs on Tinker cloud

**Demo potential:** 🔥🔥🔥 — Start a training run from a Telegram message. This is the core hackathon thesis.

---

### 5. 🖥️ Multiple Terminal Backends

**OpenClaw:** Local execution only (exec tool). No container isolation, no cloud execution.

**Hermes:**
| Backend | Use case |
|---------|----------|
| `local` | Default — runs on host |
| `docker` | Isolated containers, read-only root fs |
| `ssh` | Remote server — agent can't touch its own code |
| `singularity` | HPC / rootless containers |
| `modal` | Serverless cloud — hibernates when idle |
| `daytona` | Persistent cloud dev environments |

**Demo potential:** 🔥 — "Agent runs untrusted code in Modal, doesn't touch your machine."

---

### 6. ⚡ execute_code (Programmatic Tool Calling)

**OpenClaw:** No equivalent.

**Hermes:**
- `execute_code` tool: agent writes Python that calls other tools via RPC
- Collapses multi-step pipelines (e.g. "fetch 50 URLs, parse each, aggregate") into a single inference turn
- Zero extra context cost — the code runs outside the LLM context window
- Like giving the agent a for-loop over its own tools

**Demo potential:** 🔥🔥 — "Summarise 50 GitHub issues" in one agent turn, not 50.

---

### 7. 🤝 Honcho User Modeling

**OpenClaw:** USER.md is manually curated. Static. Agent reads it but doesn't update it automatically in a structured way.

**Hermes:**
- Honcho runs alongside memory in hybrid mode
- AI-generated user model: builds a dialectic understanding of you across sessions and platforms
- Honcho synthesises: communication style, preferences, technical level, recurring patterns
- Works cross-platform — your Telegram history informs your Discord sessions

**Demo potential:** 🔥 — Subtle but real: agent that actually knows you better over time.

---

### 8. 🌐 Skills Hub Breadth

**OpenClaw:** ClawHub only.

**Hermes:** 7 integrated sources:
- `official` — maintained in the Hermes repo itself
- `skills-sh` — Vercel's public skills directory
- `well-known` — URL-based discovery (any site can publish `/.well-known/skills/index.json`)
- `github` — direct repo installs, custom taps
- `clawhub` — same as OpenClaw
- `lobehub` — converts LobeHub agent catalog to installable skills
- `claude-marketplace` — Anthropic skills repo + aiskillstore

**Demo potential:** 🔥 — `hermes skills install openai/skills/k8s` — install from OpenAI's own skills repo.

---

## Demo Showcase Plan

Three demos, ranked by impact:

### Demo A: Discord Voice Channel 🎙️
**The moment:** Join a Discord VC → ask the bot a question out loud → it speaks back.
- `hermes gateway` running
- `/voice join` in a Discord text channel
- Have a live voice conversation
- Bot transcribes → agents → TTS reply → speaks in VC

### Demo B: Training Run From Chat 🧬
**The moment:** Send a Telegram message → agent starts an RL training run → monitors it.
- "Start training on GSM8K"
- Agent calls `rl_list_environments` → `rl_select_environment("gsm8k_tinker")` → `rl_start_training()`
- "Check how it's going" → `rl_check_status` → WandB metrics returned in chat

### Demo C: Agent Learns a Skill 🤖
**The moment:** Ask agent to do a complex task → it completes it → proactively writes a skill so it remembers.
- "Set up a Python project with pytest, black, and ruff"
- Agent does it in 8+ steps
- Agent writes `python-project-setup` skill capturing the workflow
- Next day: "Set up another Python project" → agent loads its own skill and does it in 2 steps
