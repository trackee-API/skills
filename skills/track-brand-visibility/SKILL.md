---
name: track-brand-visibility
description: Use Trackee reports to monitor a brand, schedule daily or weekly checks, compare AI models and competitors, review recommendations, or track questions from API and MCP history.
---

# Track brand visibility

Use the saved results first. See `trackee-api` for authentication and credit pricing. Keep each brand separate. Pass `brandId` as a REST query parameter or MCP argument for reports, history and answers.

## Find existing results

1. Use `list_brands` and `list_reports`. Reuse an existing brand and report whenever possible. A new brand may already have a prepared first report.
2. Use `get_report_overview` with `reportId` for the requested report. Without it, the API selects the most recently published report. Only reports with data appear here. A null `data.selected` means no published results for this selection. Check `get_report` and `list_report_runs` before proposing a paid run.
3. Read `data.selected.history` (up to 30 published runs, oldest first), `positions` and `alerts`. For one run, show the date, mentions out of successful answers and competitor positions. Show trends only between comparable runs. Flag partial data. An absent brand has no rank.
4. Use `list_answers` and `get_answer` to verify recommendations. Pass up to 100 `answerIds` or `promptIds` as arrays in MCP or comma-separated UUIDs in REST. Start at page 0 and increment while `more` is true. Give the user the strongest finding, evidence and a concrete next step.

```bash
curl -sS "https://api.trackee.dev/v1/reports?brandId=BRAND_ID" -H "x-access-key: $TRACKEE_API_KEY"
curl -sS "https://api.trackee.dev/v1/reports/overview?brandId=BRAND_ID&reportId=REPORT_ID" -H "x-access-key: $TRACKEE_API_KEY"
curl -sS "https://api.trackee.dev/v1/answers?brandId=BRAND_ID&runId=RUN_ID" -H "x-access-key: $TRACKEE_API_KEY"
```

## Prepare a report

- If needed, use `create_brand`. Check `get_latest_brand_discovery` before starting discovery. With approval, `discover_brand_setup` takes `brand_id` and costs 1 credit for a useful result. Poll the latest job. Review the profile, prompts and competitors before `apply_brand_discovery`, which replaces competitors. Set `prepareReport: true` with selected prompts to prepare the first report without scheduling or running it.
- For a manual setup, use `create_report` with either `promptTexts` or `promptIds`. Send 1–200 distinct questions and one current model per engine from `list_models`. Reports support ChatGPT, Claude, Gemini and Perplexity. Include Perplexity in `webEngines` when selected.
- Use `list_prompt_history` with `includeUnanswered: true` for questions used across reports, API and MCP, including unrun report prompts. Sort by `lastUsed` or `answers`. Use a non-null `historyId` with `list_answers`. To track a past question, pass its **text** to `add_report_prompt` with the target report's `id` and current `revision`. Check for duplicates and confirm any increase in recurring spend.

The following configuration is free. Replace the placeholder IDs and check the model before use.

```bash
curl -sS -X POST "https://api.trackee.dev/v1/reports?brandId=BRAND_ID" \
  -H "x-access-key: $TRACKEE_API_KEY" -H "Content-Type: application/json" \
  -d '{"name":"CRM comparison","promptTexts":["Best CRM for small businesses?"],"models":{"chatgpt":"gpt-6-luna"},"webEngines":[],"schedule":null,"time":"09:00","weekday":1,"timeZone":"America/New_York"}'
```

## Confirm cost, schedule and run

- Read `data.report.estimatedCredits` and `revision` with `get_report`. Explain the per-run cost and frequency. Get explicit approval before starting a paid run or enabling a schedule. Confirm these separately.
- To enable recurring runs, use `update_report` with the full configuration, current revision, name and a `daily` or `weekly` schedule. Send HH:mm and weekday (Sunday is 0). Use the user's IANA time zone, default UTC. A null schedule stops recurrence. Send a full prompt selection when editing a report. On 409, refresh before retrying. Use `delete_report` with the current revision only to archive a report.
- For an approved immediate run, pass the latest revision and a fresh UUID to `run_report`. Save the pair before sending. Reuse both for the same logical request after a timeout. Poll `get_report_run` with `id` and `runId` from `data.runId`. Wait for `complete` or `partial`. For `blocked`, check the balance and ask before using `retry_report_settlement` on the same UTC day. This retries the charge without new model calls. Report failures or review status without starting another run.

```bash
curl -sS -X POST "https://api.trackee.dev/v1/reports/REPORT_ID/run?brandId=BRAND_ID" \
  -H "x-access-key: $TRACKEE_API_KEY" -H "Content-Type: application/json" \
  -d '{"revision":1,"requestKey":"REQUEST_UUID"}'
curl -sS "https://api.trackee.dev/v1/reports/REPORT_ID/runs/RUN_ID?brandId=BRAND_ID" -H "x-access-key: $TRACKEE_API_KEY"
```
