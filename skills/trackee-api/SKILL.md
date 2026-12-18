---
name: trackee-api
description: Route raw Trackee MCP, REST API, curl, and OpenAPI work. Use when the user asks for Trackee API docs, trackee.dev, trackee-mcp, curl examples, REST API examples, OpenAPI paths, endpoint schemas, auth, credit costs, or low-level tool routing. Also use for Node and Python SDK questions. For concrete workflows, prefer the focused Trackee skills for AI visibility, mentions and citations, brand tracking, and keyword and SEO research.
---

# Trackee API

## Overview

Use this as the shared Trackee routing layer. The default path is the REST API with `curl`, which needs nothing beyond a `TRACKEE_API_KEY`. MCP is optional: if the client already has the Trackee MCP tools configured, use them; if not, REST covers every capability on its own. For application code, check the official [Node SDK](https://github.com/trackee-API/trackee-node) or [Python SDK](https://github.com/trackee-API/trackee-python). Compare the installed version with OpenAPI before relying on a method.

Do not build or suggest a separate CLI unless the user explicitly asks for terminal-first batch workflows.

## Access Paths

- REST API (default): `https://api.trackee.dev` with `x-access-key: <access key>`. Needs only a `TRACKEE_API_KEY`.
- OpenAPI spec: `https://api.trackee.dev/documentation/json` (also served at `/openapi.json`).
- Hosted MCP (optional): `https://mcp.trackee.dev/mcp` with OAuth or an organization key in the `x-access-key` or bearer header. Keep secrets out of URLs.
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

Check AI visibility for a brand and prompt:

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
- Brands: `list_brands`, `create_brand`, `get_brand`, `update_brand`, `delete_brand`, `get_brand_overview`, `get_brand_timeline`, `get_snapshots`.
- Trackers and monitoring: `create_tracker`, `list_trackers`, `get_tracker`, `update_tracker`, `delete_tracker`, `run_tracker`, `get_alerts`, `get_recommendations`.
- Bulk scans: `create_scan`, `get_scan`, `list_scans`.
- Saved inputs and discovery: `set_brand_prompts`, `set_brand_competitors`, `set_brand_keywords`, `discover_brand_setup`, `get_brand_discovery`.
- Alert delivery: `list_notifications`, `create_notification`, `update_notification`, `delete_notification`, `test_notification`. Webhooks are signed and best effort. Use stored alerts to recover missed events.
- Google connections: `list_integrations`, `get_ai_assistant_traffic`, `get_search_console_queries`, `track_query_as_prompt`, `track_query_as_keyword`. Pass the matching GA4 or Search Console integration ID.
- Account and discovery: `api_health`, `list_models`, `get_usage`. Usage accepts inclusive monthly `from` and `to` (YYYY-MM) and 1–90 recent UTC `days` (default 30).

## Credits

Check the maximum cost before a paid request. State the cost before large batches, and prefer free reads when they answer the question.

- Live visibility and tracker runs cost 3 credits per successful check or 6 for Grok. Sentiment adds 1 per check.
- Raw prompts cost 3 credits per successful engine or 6 for Grok. Live requests need the full estimated balance up front.
- Explicit `web_search` adds 8 per check on live visibility, raw prompts and bulk scans. Trackers run without this option.
- Brand discovery costs 20 credits for useful completed results. Polling is free.
- Google rank: 1 credit per keyword.
- AI mentions, mentions history, citations: 35 credits each (they hit the AI mentions dataset).
- Keyword volume: 1 credit per keyword, with a 20-credit floor per call.
- AI keyword volume: 2 credits per keyword. Keyword ideas: 3 credits.
- Competitors: 5. Domain overview: 5. Backlinks: 8. Ranked keywords: 10. On-page audit: 2.
- Bulk scans charge 5 credits per prompt and engine up front, plus 1 per check with sentiment.
- Free: `get_recommendations`, `get_alerts`, `get_snapshots`, `get_brand_*`, and managing brands and trackers. Scheduled tracker runs spend visibility credits when they fire.

## Hard Rules

- Engines are `chatgpt`, `claude`, `gemini`, `perplexity` and `grok`. Use `list_models` for current models. Grok accepts at most 500 characters per prompt. Bulk scans support only `chatgpt`, `claude` and `gemini` (1–25 prompts).
- Pass a `brandId` on `get_visibility` when the result should be saved to a brand's history; omit it for a one-off check. Both visibility and scans still require `brand`. A missing or inaccessible saved brand returns 404.
- Recommendations and alerts read stored history. They only return useful data after visibility checks or a tracker have run for that brand.
- `get_mentions` and `get_citations` accept a `domain` alongside the brand. Include it to disambiguate common brand names.
- Bulk scans are asynchronous: `create_scan` returns an id with status `pending`; poll `get_scan` until `data.done` is true.
- Do not invent response fields. Discover them from Trackee tools or the OpenAPI spec.

## Common REST Endpoints

- `GET /v1/health`, `GET /v1/health/auth`
- `POST /v1/visibility`
- `POST /v1/prompts/run`
- `POST /v1/rank`
- `POST /v1/mentions`, `POST /v1/citations`
- `POST /v1/keywords`, `POST /v1/ai-keyword-volume`, `POST /v1/keyword-ideas`
- `POST /v1/competitors`, `POST /v1/ranked-keywords`, `POST /v1/domain-overview`, `POST /v1/backlinks`, `POST /v1/audit`
- `GET/POST /v1/brands`, `GET /v1/snapshots`
- `GET/POST /v1/trackers`, `GET /v1/alerts`, `POST /v1/recommendations`
- `POST /v1/scans`, `GET /v1/scans/{id}`
- `GET /v1/usage`, `GET /v1/models`, `POST /v1/mentions/history`
- `POST /v1/brand-discoveries`, `GET /v1/brand-discoveries/{id}`
- `GET /v1/integrations`, `POST /v1/integrations/connect-link`
- `GET /v1/notifications`, `POST /v1/notifications`

## Output Standards

- State which tools or API surfaces were used and what the call cost in credits.
- Include ids (brand id, scan id, tracker id) needed for follow-up operations.
- Report per-engine results plainly, and call out when a brand is not mentioned.
- Do not expose access keys or secrets.
