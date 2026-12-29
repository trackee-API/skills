---
name: track-brand-visibility
description: Save a brand, schedule recurring AI visibility reports, and read existing change alerts and prioritized recommendations. Use when the user wants to monitor a brand over time, schedule checks, inspect recorded changes in mentions, run a bulk scan of many prompts, or turn stored visibility data into a to-do list.
---

# Track Brand Visibility

## Overview

Use a saved report for recurring checks or a bulk scan for a single batch. See `trackee-api` for authorization and pricing.

## Workflow

1. Reuse a saved brand or call `create_brand`. Keep `data.id` as `brandId`.
2. Use `list_prompts` and `create_prompt` for that brand. Choose 1–10 saved prompt IDs. Reports support ChatGPT, Claude, Gemini and Perplexity. Always include Perplexity in `webEngines` when selected. Check `list_models` for current model IDs and `modelSurcharges`.
3. Estimate each prompt separately. Count 1 credit per group of up to 3 engines, add each model surcharge, then add 2 per group of up to 3 engines in `webEngines`. Round each group count up. Show the estimated spend per run and the frequency before scheduling.
4. Save settings with `create_report`. Use a null schedule for manual runs, or daily or weekly in UTC for recurring checks. Saving and reading settings are free. Each run charges for successful engines.
5. Before a manual run, check `data.report.estimatedCredits` with `get_report`. Send its revision and a new UUID `requestKey` to `run_report`. Reuse both on retries to prevent duplicate charges. Poll `get_report_run` with the brand, report and run IDs.
6. Read published answers with `list_answers` or `get_answer`. Check `get_alerts` for recorded changes and `get_recommendations` for suggestions based on stored snapshots. Reads are free.

## Curl Examples

Save a brand and use the returned ID in place of `BRAND_ID`.

```bash
curl -s -X POST "https://api.trackee.dev/v1/brands" \
  -H "x-access-key: $TRACKEE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Notion",
    "domain": "notion.so",
    "competitors": ["Confluence", "Obsidian"],
    "engines": ["chatgpt", "claude", "gemini", "perplexity"]
  }'
```

Save a prompt for this brand. Replace `PROMPT_ID` below with the returned `data.id`.

```bash
curl -s -X POST "https://api.trackee.dev/v1/prompts?brandId=BRAND_ID" \
  -H "x-access-key: $TRACKEE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"text": "best note-taking app"}'
```

This daily report at 09:00 UTC costs up to 5 credits per run (2 groups + 1 for Sonnet + 2 for Perplexity search). Search on all four would bring the total to 7. For manual runs only, replace `"daily"` with `null`.

```bash
curl -s -X POST "https://api.trackee.dev/v1/reports?brandId=BRAND_ID" \
  -H "x-access-key: $TRACKEE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Note-taking app visibility",
    "promptIds": ["PROMPT_ID"],
    "models": {
      "chatgpt": "gpt-6-luna",
      "claude": "claude-sonnet-5-5",
      "gemini": "gemini-3.8-flash",
      "perplexity": "sonar"
    },
    "webEngines": ["perplexity"],
    "schedule": "daily",
    "time": "09:00",
    "weekday": 0
  }'
```

Check `data.estimatedCredits` in the creation response. Use the returned `data.id` as `REPORT_ID` for a free settings check.

```bash
curl -s "https://api.trackee.dev/v1/reports/REPORT_ID?brandId=BRAND_ID" \
  -H "x-access-key: $TRACKEE_API_KEY"
```

Read change alerts and recommendations (both free):

```bash
curl -s "https://api.trackee.dev/v1/alerts?brand_id=BRAND_ID" \
  -H "x-access-key: $TRACKEE_API_KEY"

curl -s -X POST "https://api.trackee.dev/v1/recommendations" \
  -H "x-access-key: $TRACKEE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "brandId": "BRAND_ID" }'
```

## Bulk Scans (async)

Scans accept 1–25 prompts and only ChatGPT, Claude and Gemini. The example charges 4 credits up front (2 prompts × 2 credits for one group with Sonnet). With `web_search: true` it charges 8. Sentiment is included. Each prompt starts a new group.

```bash
curl -s -X POST "https://api.trackee.dev/v1/scans" \
  -H "x-access-key: $TRACKEE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "brand": "Notion",
    "prompts": ["best note-taking app", "best wiki for teams"],
    "engines": ["chatgpt", "claude", "gemini"]
  }'
```

The response returns an id with `status: "pending"`. Poll until `done` is true:

```bash
curl -s "https://api.trackee.dev/v1/scans/SCAN_ID" \
  -H "x-access-key: $TRACKEE_API_KEY"
```

## Agencies and Many Brands

Each brand is its own tracked workspace. For an agency managing many clients, create one brand per client (15 on Standard, 150 on Pro), manage reports for each, and read alerts and recommendations per `brandId`. The same pattern is available with no code in the [dashboard](https://trackee.dev/dashboard/track/brands).

## Common Pitfalls

- Scheduled reports do not trigger alert notifications or write legacy snapshots. Use `get_visibility` with `brandId` to build snapshots for recommendations.
- Polling `get_scan` is free. Wait for `done` before treating scan results as final.
