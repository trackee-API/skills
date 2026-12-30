---
name: trackee-api
description: Route raw Trackee MCP, REST API, curl, and OpenAPI work. Use when the user asks for Trackee API docs, trackee.dev, trackee-mcp, curl examples, REST API examples, OpenAPI paths, endpoint schemas, auth, credit costs, or low-level tool routing. Official Node.js and Python SDKs exist, but curl needs no install. For concrete workflows, prefer the focused Trackee skills for AI visibility, mentions and citations, brand tracking, and keyword and SEO research.
---

# Trackee API

## Overview

Use this as the shared Trackee routing layer. The default path is the REST API with `curl`, which needs nothing beyond a `TRACKEE_API_KEY`. MCP is optional: if the client already has the Trackee MCP tools configured, use them; if not, REST covers every capability on its own. If the project is already Node.js or Python, the official SDKs (`@trackee/node` on npm, docs at `https://trackee.dev/docs/ai/sdks/node` and `https://trackee.dev/docs/ai/sdks/python`) are an alternative to raw HTTP.

Do not build or suggest a separate CLI unless the user explicitly asks for terminal-first batch workflows.

## Access Paths

- REST API (default): `https://api.trackee.dev` with `x-access-key: <access key>`. Needs only a `TRACKEE_API_KEY`.
- OpenAPI spec: `https://api.trackee.dev/documentation/json` (also served at `/openapi.json`).
- Hosted MCP (optional): `https://mcp.trackee.dev/mcp` with `Authorization: Bearer <access key>`. If the client cannot send headers, use `https://mcp.trackee.dev/mcp?access_key=<access key>`.
- Dashboard and API keys: `https://trackee.dev/dashboard`.

Do not ask the user for an API key unless a live call is required and no key is configured.

## REST API with curl

REST is the default execution path and needs only a `TRACKEE_API_KEY`. Use it directly; reach for MCP tools only when the client already has them configured.

Authentication. The skills read the key from `TRACKEE_API_KEY` (for example a `.env` file with `TRACKEE_API_KEY=...`). Never print the key back or commit `.env`:

```bash
export TRACKEE_API_KEY="YOUR_TRACKEE_ACCESS_KEY"
```

Health and auth check:

```bash
curl -s "https://api.trackee.dev/v1/health/auth" \
  -H "x-access-key: $TRACKEE_API_KEY"
```

Check visibility across four engines (2 credits with default models if all succeed).

```bash
curl -s -X POST "https://api.trackee.dev/v1/visibility" \
  -H "x-access-key: $TRACKEE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "brand": "Linear",
    "prompt": "best project management tool for startups",
    "engines": ["chatgpt", "claude", "gemini", "perplexity"]
  }'
```

Use `https://api.trackee.dev/documentation/json` as the REST source of truth. If an endpoint path, request body, enum, or response shape is uncertain, fetch the OpenAPI spec (or use MCP docs) before inventing a value.

## Tool Routing

- AI visibility: `get_visibility` (does AI mention a brand for a prompt), `run_prompt` (raw model answers), `get_rank` (Google position + AI Overview presence).
- AI mentions and citations: `get_mentions`, `get_mentions_history`, `get_citations`.
- Keywords and SEO: `get_keyword_volume`, `get_ai_keyword_volume`, `get_keyword_ideas`, `get_competitors`, `get_ranked_keywords`, `get_domain_overview`, `get_backlinks`, `get_audit`.
- Brands: `list_brands`, `create_brand`, `get_brand`, `update_brand`, `delete_brand`.
- Models and saved prompts: `list_models`, `create_prompt`, `list_prompts`, `get_prompt`, `update_prompt`, `delete_prompt`, `list_prompt_history`, `list_answers`, `get_answer`.
- Reports: `create_report`, `list_reports`, `get_report`, `update_report`, `delete_report`, `run_report`, `list_report_runs`, `get_report_run`.
- Report prompts and recommendations: `add_report_prompt`, `get_report_overview`. Read recommendations in `data.selected.alerts`. Use `retry_report_settlement` only with approval for a blocked charge.
- Setup: `get_latest_brand_discovery`, `discover_brand_setup` (1 credit for a useful result), `apply_brand_discovery`. See `track-brand-visibility` for the full workflow.
- Account: `get_usage`.

## Credits

Every priced call spends credits. Confirm the cost before paid calls and recurring schedules, and prefer free reads when they answer the question.

### Visibility, raw prompts and reports

Use `list_models` or `GET /v1/models` for free. For each selected engine, look up the override or its `default` in that engine's `modelSurcharges`. Count each prompt separately.

1. Charge 1 credit per group of up to 3 engines, rounding up.
2. Add the surcharge for **each** selected model. Luna, Haiku, Flash, Flash-Lite and all Sonar models add 0. Sol, Sonnet, Hydrogen and Grok add 1 each. Opus and Carbon add 2 each.
3. Add 2 credits per group of up to 3 engines using web search, rounding up separately. Sentiment is included.

One engine costs 1, 2 or 3 credits before search. For live calls, the four default models for ChatGPT, Claude, Gemini and Perplexity cost 2 (2 groups). Claude defaults to Haiku. All five cost 3 with Grok, or 7 with search on all five. Reports support ChatGPT, Claude, Gemini and Perplexity. Perplexity requires web search in reports. With all four defaults, a report costs 4 credits per prompt if only Perplexity searches and 6 if all four search.

Budget for all requested engines. Visibility checks, raw prompts and report runs charge only for successes. Check `estimatedCredits` before a report run. Never combine different prompts into a group.

### Other operations

- Google rank: 1 credit per call, for up to 3 keywords. Send them together in `keywords`.
- AI mentions, mentions history, citations: 2 credits each.
- Keyword volume: 2 credits per call, for up to 100 keywords.
- AI keyword volume: 1 credit per call, for up to 100 keywords.
- Keyword ideas, competitors, domain overview, backlinks, ranked keywords, on-page audit: 1 credit each.
- Saved brands are limited by plan: 1 on Free and Starter, 15 on Standard, 150 on Pro. `create_brand` returns 403 at the limit.
- Free: published reports, recommendations, prompt history, answers, and managing brands, prompts and reports. Manual and scheduled report runs spend credits.

## Hard Rules

- Engines are `chatgpt`, `claude`, `gemini`, `perplexity`, `grok`. Do not invent others.
- Pass a `brandId` on `get_visibility` or `run_prompt` when the result should be saved to a brand's history; omit it for a one-off check.
- Use `promptTexts` or `promptIds` to configure a report. A null schedule keeps it manual. Check `estimatedCredits` and get approval before running. Reuse the same UUID requestKey and revision on retries. Poll `get_report_run` for the returned runId.
- `get_mentions` and `get_citations` accept a `domain` alongside the brand. Include it to disambiguate common brand names.
- Do not invent response fields. Discover them from Trackee tools or the OpenAPI spec.

## Common REST Endpoints

- `GET /v1/health`, `GET /v1/health/auth`
- `POST /v1/visibility`
- `POST /v1/prompts/run`
- `POST /v1/rank`
- `POST /v1/mentions`, `POST /v1/citations`
- `POST /v1/keywords`, `POST /v1/ai-keyword-volume`, `POST /v1/keyword-ideas`
- `POST /v1/competitors`, `POST /v1/ranked-keywords`, `POST /v1/domain-overview`, `POST /v1/backlinks`, `POST /v1/audit`
- `GET/POST /v1/brands`
- `GET /v1/models`, `GET/POST /v1/prompts?brandId=...`, `GET/POST /v1/reports?brandId=...`
- `GET /v1/reports/overview?brandId=...`, `GET /v1/prompts/history?brandId=...&includeUnanswered=true`, `GET /v1/answers?brandId=...`
- `POST /v1/reports/:id/prompts?brandId=...`, `POST /v1/reports/:id/run?brandId=...`, `GET /v1/reports/:id/runs/:runId?brandId=...`
- `GET /v1/usage`

## Output Standards

- State which tools or API surfaces were used and what the call cost in credits.
- Include ids (brand id, report id, run id) needed for follow-up operations.
- Report per-engine results plainly, and call out when a brand is not mentioned.
- Do not expose access keys or secrets.
