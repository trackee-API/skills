---
name: track-brand-visibility
description: Save a brand, schedule recurring AI-visibility scans, and pull change alerts and prioritized recommendations. Use when the user wants to monitor a brand over time, set up trackers or scheduled checks, get notified when AI drops or adds a mention, run a bulk scan of many prompts, or turn stored visibility data into a to-do list.
---

# Track Brand Visibility

## Overview

One check is a snapshot. Monitoring needs history. This skill saves a brand, schedules trackers that build that history, and reads the alerts and recommendations that history unlocks. Use `trackee-api` for tool names, auth, credits, and REST examples.

The loop: save a brand, add prompts and competitors, schedule a tracker, then read alerts and recommendations as the snapshots accumulate.

## Workflow

1. Save the brand with `create_brand` (name, domain, prompts, competitors, engines). Use the returned `data.id` as `brandId`.
2. Schedule recurring checks with `create_tracker` for that `brandId`. Use `intervalMinutes` (minimum 60), or `cronExpression` with an IANA `timezone`. Set `runNow` to enqueue an immediate run and check `runQueued`. Each successful prompt and engine costs 3 credits or 6 for Grok, plus 1 with `captureSentiment`.
3. Let snapshots build. Read history with `get_brand_overview`, `get_brand_timeline`, or `get_snapshots` (all free).
4. Pull change alerts with `get_alerts`: mention lost or gained, a new competitor, a position move, a sentiment shift. Free.
5. Turn history into a ranked to-do list with `get_recommendations` for the `brandId`. Free.
6. To scan a whole prompt set at once instead of scheduling, use a bulk scan (below).

## Curl Examples

Save a brand:

```bash
curl -s -X POST "https://api.trackee.dev/v1/brands" \
  -H "x-access-key: $TRACKEE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Notion",
    "domain": "notion.so",
    "prompts": ["best note-taking app", "best wiki for teams"],
    "competitors": ["Confluence", "Obsidian"],
    "engines": ["chatgpt", "claude", "gemini", "perplexity"]
  }'
```

To suggest prompts, call `discover_brand_setup` with `brand_id` and poll `get_brand_discovery`. Useful results cost 20 credits. Review the suggestions before saving them. The SEO watchlist is separate from confirmed competitors.

Schedule a daily tracker for the brand:

```bash
curl -s -X POST "https://api.trackee.dev/v1/trackers" \
  -H "x-access-key: $TRACKEE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "brandId": "BRAND_ID", "intervalMinutes": 1440, "captureSentiment": true }'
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

Run a grid of prompts times engines in one background job. Submit, then poll.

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

Check `data.done` on submission. While false, poll using `data.id`. Check `data.progress.failed` for partial or total failure.

```bash
curl -s "https://api.trackee.dev/v1/scans/SCAN_ID" \
  -H "x-access-key: $TRACKEE_API_KEY"
```

Only ChatGPT, Claude and Gemini support bulk scans. This six-check example costs 30 credits up front. Each check costs 5, plus 8 for web search and 1 for sentiment. Managing brands, trackers, alerts, and recommendations is free; scheduled tracker runs spend visibility credits when they fire.

## Agencies and Many Brands

Each brand is its own tracked workspace. For an agency managing many clients, create one brand per client, schedule a tracker on each, and read alerts and recommendations using `brand_id` for alerts and `brandId` for recommendations. The same pattern is available with no code in the [dashboard](https://trackee.dev/dashboard/track/brands).

## Common Pitfalls

- A visibility check with `brandId` saves snapshots for recommendations. Only tracker runs generate change alerts.
- Do not set a tracker interval below the plan minimum; keep cadence sensible to control credit spend.
- Include `brandId` on a bulk scan to save successful checks to brand history. The example above runs a standalone scan.
