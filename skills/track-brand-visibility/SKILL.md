---
name: track-brand-visibility
description: Save a brand, schedule recurring AI-visibility scans, and pull change alerts and prioritized recommendations. Use when the user wants to monitor a brand over time, set up trackers or scheduled checks, get notified when AI drops or adds a mention, run a bulk scan of many prompts, or turn stored visibility data into a to-do list.
---

# Track Brand Visibility

## Overview

One check is a snapshot. Monitoring needs history. This skill saves a brand, schedules trackers that build that history, and reads the alerts and recommendations that history unlocks. Use `trackee-api` for tool names, auth, credits, and REST examples.

The loop: save a brand, add prompts and competitors, schedule a tracker, then read alerts and recommendations as the snapshots accumulate.

## Workflow

1. Save the brand with `create_brand` (name, domain, prompts, competitors, engines). Keep the returned `brandId`.
2. Schedule recurring checks with `create_tracker` for that `brandId`. Pick an interval in minutes (for example 1440 for daily). Each run spends visibility credits.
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

Schedule a daily tracker for the brand:

```bash
curl -s -X POST "https://api.trackee.dev/v1/trackers" \
  -H "x-access-key: $TRACKEE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "brandId": "BRAND_ID", "intervalMinutes": 1440, "captureSentiment": true }'
```

Read change alerts and recommendations (both free):

```bash
curl -s "https://api.trackee.dev/v1/alerts?brandId=BRAND_ID" \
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

The response returns an id with `status: "pending"`. Poll until `done` is true:

```bash
curl -s "https://api.trackee.dev/v1/scans/SCAN_ID" \
  -H "x-access-key: $TRACKEE_API_KEY"
```

A scan costs 1 credit per 4 answers (prompts times engines), rounded up, or 3 credits per 4 answers with web search. Sentiment is included. A tracker run costs 1 credit per prompt on any mix of ChatGPT, Claude, Gemini, and Perplexity, or 2 with Grok. Managing brands, trackers, alerts, and recommendations is free; scheduled tracker runs spend visibility credits when they fire.

## Agencies and Many Brands

Each brand is its own tracked workspace. For an agency managing many clients, create one brand per client (15 on Standard, 150 on Pro), schedule a tracker on each, and read alerts and recommendations per `brandId`. The same pattern is available with no code in the [dashboard](https://trackee.dev/dashboard/track/brands).

## Common Pitfalls

- Recommendations and alerts return little until a brand has stored snapshots. Run a visibility check with the `brandId` or let a tracker fire first.
- Do not set a tracker interval below the plan minimum; keep cadence sensible to control credit spend.
- Bulk scans are asynchronous. Do not treat the immediate `pending` response as the final result; poll `get_scan`.
