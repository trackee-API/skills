---
name: audit-ai-mentions
description: Read the real AI answers that mention a brand and the pages and domains AI cites most about it. Use when the user asks what AI says about a brand, which questions surface it, which sources shape those answers, citation share of voice, or month-by-month AI mention history. This is the GEO (generative engine optimization) research skill.
---

# Audit AI Mentions

## Overview

Go past "are we mentioned" to "what exactly does AI say, and which sources drive it." Use `trackee-api` for tool names, auth, credits, and REST examples.

- Real answers that name the brand: `get_mentions` (`POST /v1/mentions`).
- Sources AI cites about the brand: `get_citations` (`POST /v1/citations`).
- Month-by-month trend: `get_mentions_history`.

Each of these costs 35 credits per call, so scope the request before running it.

## Workflow

1. Get the brand name. Ask for the brand `domain` too; it disambiguates common-word names and sharpens matching.
2. To read what AI says, call `get_mentions`. Return the triggering questions, the answer text, and the sources each answer used.
3. To find what shapes those answers, call `get_citations`. Group by `domains` for the big picture or `pages` for exact URLs.
4. Summarize: which sources dominate the brand's citation share, and where the brand's own site does or does not appear.
5. Turn it into action. The sources with the highest citation share are where to earn or fix a mention.

## Curl Examples

Real AI answers that mention a brand:

```bash
curl -s -X POST "https://api.trackee.dev/v1/mentions" \
  -H "x-access-key: $TRACKEE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "brand": "Ramp", "domain": "ramp.com" }'
```

Most-cited domains about a brand:

```bash
curl -s -X POST "https://api.trackee.dev/v1/citations" \
  -H "x-access-key: $TRACKEE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "brand": "Ramp", "domain": "ramp.com", "group_by": "domains" }'
```

Most-cited individual pages:

```bash
curl -s -X POST "https://api.trackee.dev/v1/citations" \
  -H "x-access-key: $TRACKEE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "brand": "Ramp", "domain": "ramp.com", "group_by": "pages" }'
```

## Markets

Use `platform: "google"` for AI Overviews (default) or `"chat_gpt"` for ChatGPT. Omitting both country and language selects US English. Supply `location` or `language` alone to select the first supported match. When sending both, use a supported pair. Answer language can differ. Mentions accept up to 100 results, citations up to 10. History has no limit parameter.

## Reading the Result

Read these fields inside `data`.

- Mentions: `mentions[]` has the `question`, the `answer`, and a `sources[]` list per answer. `total_mentions` is the count found.
- Citations: `citations[]` is ranked by `mentions`, each with a `share` of the whole corpus and `share_of_returned` for just the returned sources. `group_by` echoes `domains` or `pages`.

## Mentions vs Citations

- Mentions is what AI says: the answer text and the questions that produce it.
- Citations is what AI leans on: the sources behind those answers.
- Use them together. If a competitor's blog owns your citation share, that page is the thing to displace or get featured on.

## Common Pitfalls

- Do not skip `domain` for common-word brand names; results get noisy without it.
- Do not treat a single run as the whole story. Use `get_mentions_history` for the trend.
- These calls are the priciest reads at 35 credits each. Confirm scope before batching many brands.
