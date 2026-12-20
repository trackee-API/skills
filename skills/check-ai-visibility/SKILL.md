---
name: check-ai-visibility
description: Check whether ChatGPT, Claude, Gemini, Perplexity and Grok mention a brand for a prompt, where it ranks, and how it compares to competitors. Use when the user asks if AI recommends a brand, whether they show up in AI answers, their position or share of voice across AI engines, Google rank, or AI Overview presence for a keyword.
---

# Check AI Visibility

## Overview

Answer "does AI recommend this brand, and where does it rank" for a prompt across engines. Use `trackee-api` for tool names, auth, credits, and REST examples.

Three questions map to three calls:

- Does AI mention the brand for a prompt: `get_visibility` (`POST /v1/visibility`).
- What does each model actually say: `run_prompt` (`POST /v1/prompts/run`).
- Google position and AI Overview for a keyword: `get_rank` (`POST /v1/rank`).

## Workflow

1. Get the brand name and the prompt a buyer would actually ask. If the user gives a topic, phrase it as a natural question.
2. Choose engines. Use the requested engines. Omitting `engines` defaults to ChatGPT.
3. To compare against rivals, pass `competitors` so the response includes share of voice.
4. Pass `brandId` only when the result should be saved to a tracked brand's history.
5. Run `get_visibility`. Report per-engine mention (yes/no), position when mentioned, coverage, and share of voice.
6. If the user wants the wording, run `run_prompt` and quote the relevant lines plus cited sources.
7. Note the credit cost: 3 credits per successful engine or 6 for Grok, plus 8 with web search. Sentiment adds 1 credit per successful engine on visibility checks only. Raw prompts do not accept sentiment.

## Payload Shape

```json
{
  "brand": "Linear",
  "prompt": "best project management tool for startups",
  "engines": ["chatgpt", "claude", "gemini", "perplexity", "grok"],
  "competitors": ["Asana", "Jira"],
  "sentiment": false
}
```

## Curl Examples

Visibility across all five engines costs up to 18 credits without add-ons.

```bash
curl -s -X POST "https://api.trackee.dev/v1/visibility" \
  -H "x-access-key: $TRACKEE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "brand": "Linear",
    "prompt": "best project management tool for startups",
    "engines": ["chatgpt", "claude", "gemini", "perplexity", "grok"],
    "competitors": ["Asana", "Jira"]
  }'
```

One visibility check with sentiment:

```bash
curl -s -X POST "https://api.trackee.dev/v1/visibility" \
  -H "x-access-key: $TRACKEE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "brand": "Linear",
    "prompt": "best project management tool for startups",
    "engines": ["chatgpt"],
    "sentiment": true
  }'
```

See what each model says, with sources:

```bash
curl -s -X POST "https://api.trackee.dev/v1/prompts/run" \
  -H "x-access-key: $TRACKEE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "best project management tool for startups",
    "engines": ["chatgpt", "claude", "gemini", "perplexity", "grok"]
  }'
```

Google position and AI Overview for a keyword:

```bash
curl -s -X POST "https://api.trackee.dev/v1/rank" \
  -H "x-access-key: $TRACKEE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "keyword": "best running shoes", "domain": "nike.com" }'
```

## Reading the Result

Read the following fields inside `data`.

- `results[]` has one entry per engine with `mentioned` and, when listed, `position`.
- `summary` rolls up `coverage_pct`, `avg_position`, and `share_of_voice` (share of voice needs competitors in the request or on the saved brand).
- For `rank`, `ai_overview.present` says whether Google shows an AI Overview, and `ai_overview.cited` says whether the domain is referenced in it.

## Common Pitfalls

- Do not test a brand name as the prompt. Use the buyer question the brand wants to win.
- Do not invent engines. Only `chatgpt`, `claude`, `gemini`, `perplexity` and `grok` are valid. Grok prompts are limited to 500 characters.
- A single check is a snapshot in time. For trends, use `track-brand-visibility` to schedule it.
- Share of voice is null when neither the request nor a saved brand provides competitors.
