# Trackee Skills

Workflow-first skills for AI agents using [Trackee](https://trackee.dev) to track AI visibility and SEO: whether ChatGPT, Claude, Gemini, Perplexity, and Grok mention a brand, Google rankings and AI Overviews, the sources AI cites, keywords, competitors, backlinks, and on-page audits.

The skills work standalone against the Trackee REST API. All you need is a `TRACKEE_API_KEY`. No MCP server, SDK, or CLI required. If your agent also has the Trackee MCP configured, the skills can use those tools instead, but MCP is entirely optional.

## Install All Trackee Skills

```bash
npx skills add trackee-API/skills --all
```

Use `--all` so you get the full Trackee skill set without an interactive picker. After install, the individual skills are available for focused slash-style usage such as `/check-ai-visibility`, `/audit-ai-mentions`, and `/keyword-seo-research`.

Prefer to clone instead:

```bash
git clone https://github.com/trackee-API/skills.git
```

## Set Your API Key

Copy `.env.example` to `.env` and fill in your key:

```bash
cp .env.example .env
```

```bash
TRACKEE_API_KEY=your_access_key_here
```

Get a key from the [Trackee dashboard](https://trackee.dev/dashboard). The same key works for REST and MCP.

REST API (the default, no MCP needed). The skills attach the key as the `x-access-key` header:

```bash
export TRACKEE_API_KEY="your_access_key_here"

curl -s -X POST "https://api.trackee.dev/v1/visibility" \
  -H "x-access-key: $TRACKEE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "brand": "Linear", "prompt": "best project management tool for startups" }'
```

OpenAPI spec: `https://api.trackee.dev/documentation/json`.

## Optional: Use MCP

The skills do not require MCP. If you prefer a tool-calling client, Trackee also runs a hosted MCP server. Point your client at it with the same key:

```json
{
  "mcpServers": {
    "trackee": {
      "url": "https://mcp.trackee.dev/mcp",
      "headers": {
        "Authorization": "Bearer YOUR_TRACKEE_ACCESS_KEY"
      }
    }
  }
}
```

If your client cannot send custom headers, append the key to the URL instead:

```text
https://mcp.trackee.dev/mcp?access_key=YOUR_TRACKEE_ACCESS_KEY
```

There is nothing to install and nothing to run locally. See the [MCP guide](https://trackee.dev/docs/ai/mcp) for client-specific setup.

## Available Skills

Install with `--all` so users receive every skill in one command.

| Skill | Use it when you want to... | Output |
|---|---|---|
| [`trackee-api`](skills/trackee-api/) | Route raw Trackee REST/curl/OpenAPI/MCP tasks and understand credits and prerequisites | Correct API plan, auth and cost guidance |
| [`check-ai-visibility`](skills/check-ai-visibility/) | Check if AI models mention a brand for a prompt, plus Google rank and AI Overviews | Per-engine mention, position, and share of voice |
| [`audit-ai-mentions`](skills/audit-ai-mentions/) | Read the real AI answers that name a brand and the sources AI cites | Answers, citation share, and history |
| [`track-brand-visibility`](skills/track-brand-visibility/) | Save brands, schedule reports, and review results and recommendations | Brand ids, reports, trends, ranked fixes |
| [`keyword-seo-research`](skills/keyword-seo-research/) | Research keywords, competitors, rankings, backlinks, and on-page issues | Keyword and SEO data for a domain or term |

## Example Prompts

```text
Does ChatGPT recommend Linear for "best project management tool for startups"? Check every engine.
```

```text
Pull the real AI answers that mention Ramp and the domains those answers cite the most.
```

```text
Add a brand for notion.so, estimate the cost of a daily report across ChatGPT, Claude, Gemini and Perplexity with search on Perplexity, then show me the schedule.
```

```text
Find the keywords canva.com ranks for and the competitors showing up for "design tool".
```

## How the Skills Work Together

```text
trackee-api
  |- check-ai-visibility
  |- audit-ai-mentions
  |- track-brand-visibility
  `- keyword-seo-research
```

Use `trackee-api` as the shared routing and hard-rules layer. The workflow skills should produce useful outcomes, not raw endpoint dumps.

## Design Principles

1. Treat `https://api.trackee.dev/documentation/json` as the REST source of truth.
2. Workflow first, API second.
3. REST is the default and works on its own. Use the Trackee MCP tools only if a client already has them configured. Official Node.js and Python SDKs exist, but the skills do not need them.
4. Do not invent fields, engines, or response shapes. Discover them from Trackee tools or OpenAPI.
5. Every priced call spends credits. Confirm spend before paid calls or scheduling, and prefer the free reads (report overview, answer history) when they answer the question.
6. Instant endpoints (visibility, rank, mentions, keywords) answer one-off questions. Scheduled reports build answer history. Read recommendations from published reports with `get_report_overview`.
7. Pass a `brandId` on visibility checks when you want the result saved to a brand's history.
8. Never print or commit the access key.
