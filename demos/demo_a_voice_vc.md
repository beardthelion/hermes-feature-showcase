# Demo A: Discord Voice Channel

**What this shows:** Hermes joins a Discord voice channel and has a live spoken conversation.
OpenClaw cannot do this at all — it has TTS output but zero microphone/VC support.

## Setup

```bash
# 1. Install Hermes with voice + messaging support
pip install "hermes-agent[all]"

# 2. Configure Discord bot
hermes gateway setup  # follow prompts for Discord

# 3. Install system deps
sudo apt install libopus0 ffmpeg  # Linux
# brew install opus ffmpeg        # macOS

# 4. Install local STT (free, no API key)
pip install faster-whisper

# 5. Start the gateway
hermes gateway
```

## The Demo Flow

In Discord:
1. Join a voice channel
2. In a text channel: type `/voice join`
3. Bot joins your voice channel
4. Speak naturally: *"What's the current Python version?"*
5. Bot transcribes → processes → replies via TTS in the VC

## What to say for a good demo

- *"Summarise what reinforcement learning is in two sentences"*
- *"What are the five largest files on this server?"* (uses terminal tool, speaks the result)
- *"Search the web for the latest Hermes model release"*

The key moment: the bot *doing things* (web search, terminal commands) and speaking the results
back in voice. Not just a chatbot — an agent with voice.

## Config for best results

```yaml
# ~/.hermes/config.yaml
stt:
  provider: "local"
  local:
    model: "small"  # better accuracy than base, still fast

tts:
  provider: "elevenlabs"  # or "edge" for free
  elevenlabs:
    voice_id: "pNInz6obpgDQGcFmaJgB"
```

## What to capture for video

1. Screen share showing the Discord VC
2. Show the text channel where transcripts appear: `[Voice] @user: what you said`
3. Show the bot's text response alongside the spoken reply
4. Terminal in background showing gateway logs (optional, shows it's real)
