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
2. Choose the requested engines. Omitting `engines` defaults to `chatgpt` only. Check `list_models` for current defaults and `modelSurcharges` before estimating. Set `models` for overrides.
3. To compare against rivals, pass `competitors` so the response includes share of voice.
4. Pass `brandId` only when the result should be saved to a tracked brand's history.
5. Run `get_visibility`. Report per-engine mention (yes/no), position when mentioned, coverage, and share of voice.
6. Reuse returned answers or saved history for quotes. Use `run_prompt` for raw answers when needed. Each new request is billed separately.
7. Report `credits.charged`. Per prompt, count 1 per group of up to 3 successful engines, plus each model surcharge and 2 per group of up to 3 successful engines using search. Sentiment is included.

## Payload Shape

```json
{
  "brand": "Linear",
  "prompt": "best project management tool for startups",
  "engines": ["chatgpt", "claude", "gemini", "perplexity"],
  "competitors": ["Asana", "Jira"],
  "sentiment": false
}
```

## Curl Examples

All five engines with default models cost 4 credits if all succeed (2 groups, +1 Sonnet, +1 Grok). Setting `web_search` to true adds 4.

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

Opus alone costs 3 credits including sentiment (1 base + 2 for Opus).

```bash
curl -s -X POST "https://api.trackee.dev/v1/visibility" \
  -H "x-access-key: $TRACKEE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "brand": "Linear",
    "prompt": "best project management tool for startups",
    "engines": ["claude"],
    "models": {"claude": "claude-opus-5-5"},
    "sentiment": true
  }'
```

The four engines below cost 3 credits with default models (2 groups + 1 for Sonnet).

```bash
curl -s -X POST "https://api.trackee.dev/v1/prompts/run" \
  -H "x-access-key: $TRACKEE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "best project management tool for startups",
    "engines": ["chatgpt", "claude", "gemini", "perplexity"]
  }'
```

Google position and AI Overview for a keyword:

```bash
curl -s -X POST "https://api.trackee.dev/v1/rank" \
  -H "x-access-key: $TRACKEE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "keyword": "best running shoes", "domain": "nike.com" }'
```

To check up to 3 keywords for the same 1 credit, send `keywords` instead of `keyword` and read `results[]`.

## Reading the Result

- `results[]` has one entry per engine with `mentioned` and, when listed, `position`.
- `summary` rolls up `coverage_pct`, `avg_position`, and `share_of_voice` (share of voice needs `competitors`).
- For `rank`, `ai_overview.present` says whether Google shows an AI Overview, and `ai_overview.cited` says whether the domain is referenced in it.

## Common Pitfalls

- Do not test a brand name as the prompt. Use the buyer question the brand wants to win.
- Do not invent engines. Only `chatgpt`, `claude`, `gemini`, `perplexity`, `grok` are valid.
- For trends and recommendations, use `track-brand-visibility`. Use `list_prompt_history` with `includeUnanswered: true` to find brand-linked questions, and `add_report_prompt` to track one on an existing report.
- Share of voice is null without `competitors` in the request.
