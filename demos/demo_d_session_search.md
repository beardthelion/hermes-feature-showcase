# Demo D: Cross-Session Search

**What this shows:** Hermes can find things from past conversations — even weeks ago.
OpenClaw has no equivalent. Memory files are manually curated; there's no search across sessions.

## Setup

```bash
# Session search works out of the box — all sessions go to SQLite automatically
# ~/.hermes/state.db (FTS5 full-text indexed)
hermes  # just start chatting — every session is indexed
```

## The Demo

Have a few conversations with Hermes over a few days, then:

**You:** "Last week I mentioned a bug in the auth module — what did we figure out?"

**Hermes:** calls `session_search(query="auth module bug")` →
> Found a relevant session from 7 days ago (March 7, 14:23 UTC):
> 
> You mentioned the JWT expiry wasn't being checked on refresh tokens.
> We traced it to `auth/refresh.py` line 47 — the `exp` field was being read
> from the wrong claim. Fix was to use `decoded['payload']['exp']` instead of
> `decoded['exp']`. You confirmed it worked and said you'd add a test.
>
> [Source: session 7bb08eb from 2026-03-07]

**You:** "Did we ever discuss deploying to Modal?"

**Hermes:** calls `session_search(query="Modal deployment")` →
> Yes, in two sessions:
> - March 3: You asked about Modal for the data pipeline. We discussed cold start times (~2s) and decided to keep it warm with a scheduled ping.
> - March 9: You mentioned the Modal deployment succeeded and costs were under $5/month.

## Why This Is A Big Deal

OpenClaw agents start fresh every session and rely on the human to tell them what happened before, or on curated MEMORY.md files. If something wasn't important enough to curate, it's gone.

Hermes keeps everything, indexed and searchable. The agent can recall specifics without the human having to remember to save them.

It's the difference between:
- "I know we talked about this but I didn't write it down" (OpenClaw)
- "Here's exactly what we concluded on March 7" (Hermes)
