---
name: keyword-seo-research
description: Research keywords, competitors, rankings, backlinks, and on-page SEO through Trackee. Use when the user asks for keyword search volume, AI search volume, keyword ideas, SERP competitors, the keywords a domain ranks for, a domain's organic overview, a backlink profile, or an on-page audit of a URL.
---

# Keyword and SEO Research

## Overview

The classic-SEO side of Trackee: keyword demand, competitors, rankings, links, and on-page health. Use `trackee-api` for tool names, auth, credits, and REST examples.

Pick the call that matches the question:

- Search volume for known keywords: `get_keyword_volume` (`POST /v1/keywords`). 1 credit per keyword, 20-credit floor per call.
- AI search demand for keywords: `get_ai_keyword_volume` (`POST /v1/ai-keyword-volume`). 2 credits per keyword.
- Expand a seed into ideas: `get_keyword_ideas` (`POST /v1/keyword-ideas`). 3 credits.
- Who ranks for terms: `get_competitors` (`POST /v1/competitors`). 5 credits.
- What a domain ranks for: `get_ranked_keywords` (`POST /v1/ranked-keywords`). 10 credits.
- A domain's organic footprint: `get_domain_overview` (`POST /v1/domain-overview`). 5 credits.
- A domain's backlinks: `get_backlinks` (`POST /v1/backlinks`). 8 credits.
- On-page issues for a URL: `get_audit` (`POST /v1/audit`). 2 credits.

## Workflow

1. Restate the question as one of the calls above. If the user wants a content plan, start with `get_keyword_ideas`, then check demand.
2. Default `location` to "United States" and `language` to "English" unless the user specifies otherwise.
3. Run the narrowest call that answers the question. State the credit cost first for large keyword batches.
4. Report the key numbers plainly and suggest the obvious next step (for example, the low-competition ideas worth writing, or the competitor worth mining).

## Curl Examples

Keyword ideas from a seed:

```bash
curl -s -X POST "https://api.trackee.dev/v1/keyword-ideas" \
  -H "x-access-key: $TRACKEE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "keyword": "email marketing", "limit": 25 }'
```

Search volume for a list of keywords:

```bash
curl -s -X POST "https://api.trackee.dev/v1/keywords" \
  -H "x-access-key: $TRACKEE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "keywords": ["email marketing", "crm for startups"] }'
```

AI search demand for keywords:

```bash
curl -s -X POST "https://api.trackee.dev/v1/ai-keyword-volume" \
  -H "x-access-key: $TRACKEE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "keywords": ["best crm for startups"] }'
```

Competitors ranking for terms:

```bash
curl -s -X POST "https://api.trackee.dev/v1/competitors" \
  -H "x-access-key: $TRACKEE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "keywords": ["project management", "task tracker"], "limit": 10 }'
```

What a domain ranks for:

```bash
curl -s -X POST "https://api.trackee.dev/v1/ranked-keywords" \
  -H "x-access-key: $TRACKEE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "domain": "canva.com", "limit": 25 }'
```

Domain organic overview:

```bash
curl -s -X POST "https://api.trackee.dev/v1/domain-overview" \
  -H "x-access-key: $TRACKEE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "domain": "shopify.com" }'
```

Backlink profile:

```bash
curl -s -X POST "https://api.trackee.dev/v1/backlinks" \
  -H "x-access-key: $TRACKEE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "target": "ahrefs.com" }'
```

On-page audit of a URL:

```bash
curl -s -X POST "https://api.trackee.dev/v1/audit" \
  -H "x-access-key: $TRACKEE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "url": "https://example.com/pricing" }'
```

## Common Pitfalls

- Use a language name such as `English`. Keyword ideas support `suggestions` (default), `related` and `ideas`.
- Google keyword volume reports advertiser competition in `competition_index`. Organic difficulty is a separate metric.
- Backlinks include subdomains by default. Send `include_subdomains: false` to exclude them.

- `get_keyword_volume` has a 20-credit floor per call, so batch keywords rather than calling it once per term.
- AI search volume and Google search volume are different signals. Do not present them as the same number.
- `get_audit` takes a full page URL, not a bare domain.
- Do not invent metrics. If a field is missing, say so instead of estimating.
