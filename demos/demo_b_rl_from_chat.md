# Demo B: Start an RL Training Run From Telegram

**What this shows:** The full RL pipeline — discovering environments, launching training,
monitoring metrics — controlled entirely through a chat message. No SSH, no terminal.
OpenClaw has nothing remotely close.

## Setup

```bash
# 1. Install Hermes with RL support
pip install "hermes-agent[all]"
git submodule update --init tinker-atropos

# 2. Set up API keys
hermes config set TINKER_API_KEY your-tinker-key
hermes config set WANDB_API_KEY your-wandb-key
hermes config set OPENROUTER_API_KEY your-openrouter-key

# 3. Start gateway with Telegram
hermes gateway setup  # configure Telegram
hermes gateway
```

## The Demo Conversation (via Telegram)

**You:** "What RL environments do you have available?"

**Hermes:** calls `rl_list_environments()` →
> I found 3 environments:
> - `gsm8k_tinker` — math word problems (GSM8K dataset)
> - `terminal_test` — file creation tasks
> - `real_world_tasks` — our custom hackathon environment

**You:** "Let's train on GSM8K. Set group size to 8 and start."

**Hermes:** calls `rl_select_environment("gsm8k_tinker")` → `rl_edit_config(group_size=8)` → `rl_start_training()` →
> Training started! Run ID: `gsm8k-20260314-143022`
> Spawned 3 processes: Atropos API, Tinker trainer, GSM8K environment
> Trainer will be ready in ~90 seconds. I'll check back in 5 minutes.

**You (30 min later):** "How's the training going?"

**Hermes:** calls `rl_check_status("gsm8k-20260314-143022")` →
> Training run: gsm8k-20260314-143022 (32 min elapsed)
> - Step: 47/2500
> - Reward mean: 0.312 → 0.489 (+57%)
> - Percent correct: 31.2% → 48.9%
> All 3 processes running ✅

**You:** "Stop it and get the final results."

**Hermes:** calls `rl_stop_training()` → `rl_get_results()` →
> Training stopped. Final metrics at step 47:
> - Reward: 0.489 (started: 0.312, +57%)
> - Model weights saved to: tinker-atropos/logs/gsm8k-20260314-143022/
> WandB dashboard: https://wandb.ai/...

## Why This Matters

The agent that answers your Telegram messages is orchestrating GPU training.
The loop: agent serves users → generates trajectories → those trajectories train the next model.
Closed. Grounded. No synthetic data.
