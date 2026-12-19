---
name: enum-one-insights
description: Use when answering questions about an ENUM One organization's numbers through its MCP server - pipeline, forecast, win/loss, team activity, speed to lead, first vs last touch attribution, Google Ads and Meta ad performance and breakdowns, campaigns and website analytics with breakdowns. Load the enum-one skill first.
---

# ENUM One: reports and analytics

Every report tool is read only, except the custom report tools that save reports. Reports count only the records the member's role can see, the same as in the app, so two members can get different numbers. Deal reports need `deals.view`, the activity report `activities.view`, marketing reports and website analytics `contacts.view`. The plan must include Reports (website analytics: the Visitor suite).

| Tool | Answers |
|---|---|
| `report_pipeline` | What's open in each stage now: deals, amount, weighted amount |
| `report_forecast` | Open deals by close month: overdue, next 6 months, later, no close date |
| `report_win_loss` | Closed won, closed lost and disqualified per month, win rate, reasons |
| `report_activity` | Calls, meetings, emails, notes and tasks per member |
| `report_speed_to_lead` | How fast inbound leads got a first outbound touch, by source, owner or campaign |
| `report_attribution` | Leads, deals and closed won by Original Source (first touch) vs Latest Source (last touch) |
| `report_ad_performance` | Google Ads and Meta spend per campaign (`platform` google or meta): impressions, clicks, CTR, CPC, conversions, cost per conversion, conversion rate and value, Meta apps (Facebook, Instagram), then leads, sales qualified, won, cost per lead and ROAS |
| `report_ad_breakdown` | What Google Ads and Meta reported, summed by `day`, `week`, `month`, `platform`, `campaign`, `ad_set` or `ad`; narrow it with `platform` and lists of `campaign_ids`, `ad_set_ids`, `ad_ids`. Weeks run Sunday to Saturday. Spend per day per campaign (the Campaigns page's Spend per Day): `by: "day"` with `split: "campaign"`, so each day row carries every campaign's `spend`, `clicks` and `conversions` in `campaigns` |
| `report_ad_kpis` | Campaigns → KPI Report: per Google Ads or Meta campaign, each day, Weekly Report (days 1–7, 8–14…) and Month Total row with spend, results (Meta conversations plus leads, Google conversions), cost per result, clicks (Meta link clicks), CPC, CTR, impressions, CRM leads and cost per CRM lead, each with its target and band (good up to 5% off, watch 5–10%, warn 10–20%, bad over 20%). `totals_only: true` drops the day rows |
| `set_ad_kpi_targets` | Saves a daily budget and per-day targets (`{min, max}`, min = max for one value) for a platform, or for one campaign (`campaign_id`; its targets override the platform's). Replaces what was saved; nothing set removes them. Needs marketing.manage |
| `report_web_overview` | Website visitors, visits, conversions, outcomes and a daily series |
| `report_web_breakdown` | Website traffic by `by`: channel, source, campaign, landing page, country, device, outcome, ad platform, ad campaign, ad group or ad, with the contacts behind each row; `where` filters on any other dimensions at once |
| `report_campaigns` / `report_campaign_detail` | Every campaign across Google Ads, Meta, UTM-tagged visits and WhatsApp with leads, deals and won revenue; one campaign's contacts and its visits by keyword, ad group, landing page… (enum-one-visitor skill) |
| `get_home_summary` | The Home dashboard: open deals in the usual pipeline, 90-day win rate, open tasks, 30-day activity, website visitors and unread chats and emails (`scope`: `me` or `everyone`) |

## Answering questions

Pick the tool from the question, call it, then answer in a sentence or two with the numbers and the `page` link. Break a question into calls when it spans tools, and combine filters in one call rather than filtering the answer yourself.

| Question | Call |
|---|---|
| "How much did we spend on ads last month, and what did it bring?" | `report_ad_performance` `range: last_month` (spend, leads, Sales Qualified, won, ROAS) |
| "How did our Meta ads do against target this week?" | `report_ad_kpis` `range: this_week`, `platform: meta`, `totals_only: true`; read each KPI's `band` |
| "Our Meta budget is AED 400 a day and we want 18 to 20 conversations" | `set_ad_kpi_targets` `platform: meta`, `daily_budget: 400`, `targets: { results: { min: 18, max: 20 } }` |
| "Which Meta ad sets get the cheapest conversions?" | `report_ad_breakdown` `by: ad_set`, `platform: meta`; sort by `costPerConversion` |
| "How is spend trending week by week on Google?" | `report_ad_breakdown` `by: week`, `platform: google`, `range: d90` |
| "Which ads ran in these two campaigns, and how did each do?" | `report_ad_breakdown` `by: ad`, `campaign_ids: [..., ...]` (ids from `by: campaign`) |
| "Which campaign brought the most Sales Qualified leads?" | `report_campaigns` (sorted by leads; read `qualified`) |
| "Which keywords of this campaign convert?" | `report_campaign_detail` `by: keyword` |
| "Which landing pages do paid visitors from the UAE and Saudi Arabia convert on?" | `report_web_breakdown` `by: landing_page`, `where: {"channel": ["paid_search", "paid_social"], "country": ["AE", "SA"]}` |
| "Google or Meta: which sends more visits that become contacts?" | `report_web_breakdown` `by: ad_platform` (`contacts` per row) |
| "Who on the team is slowest to reach new leads?" | `report_speed_to_lead` `by: owner` |

Filters combine: on `report_web_breakdown`, values inside one `where` key are any-of and keys are all-of, and `url_params` adds landing URL conditions. Use the values the tool returns as row keys (countries are two-letter codes, channels like `paid_search`).

## Custom reports (My Reports)

Members design their own reports in Reports → My Reports: KPIs over contacts, companies or deals, the records they count and a breakdown.

| Tool | Does |
|---|---|
| `list_custom_reports` | The member's own reports and the shared ones, with their config, `canEdit` and `email` (the member's own email schedule, or null) |
| `run_custom_report` | A report's KPI values, its breakdown and total, for its own date range or `range`/`from`/`to` |
| `create_custom_report` | Saves a new report (personal unless `shared: true`) |
| `update_custom_report` | Changes name, description, sharing or the whole `config` |
| `duplicate_custom_report` | Copies a report into a new personal one, “<name> (copy)” |
| `delete_custom_report` | Deletes it (preview first; `confirm: true` to apply) |
| `set_report_email` | Emails a report to the member: `frequency` `daily` or `weekly` (Monday), `hour` 0–23 in the organization's timezone; calling again changes it |
| `stop_report_email` | Stops the member's own email of a report |

Config: `kpis` (1–8 of `{label, metric: count|sum|avg|rate, field, f}`; `rate` is the share of the report's records that meet the KPI's own `f`, returned as a fraction, 0.25 = 25%), `f` (filters as groups of `{k, o, v}`: AND inside a group, OR between groups), `pipeline` (deals), `date_field`, `range` (the default date range, `all` for none) `group` (a dropdown, multiple choice, owner, Yes/No, text or date field: a multiple-choice record counts under each of its options, text such as `campaign` or an ad set field groups without regard to case) and `date_unit` (`day`, `week` Sunday to Saturday, or `month`, the default) for a date group. `split` adds a second field as the table's columns (leads per day by lead source: `group: "created_at"`, `date_unit: "day"`, `split: "source_id"`); `run_custom_report` then gives each row's count per column. `columns` (up to 20 list column keys, in order, e.g. `["contact.phone", "source_id", "campaign", "custom.yachts"]`) sets the records table under the breakdown, like a list view's columns (the name always comes first). The records table's layout is kept with the report as on a list: `widths` (`{"amount": 180}` in px, 60–800), `labels` (renamed headers, `{"source_id": "Lead Source"}`), `pin` (leading columns that stay in place, 0–3, the name by default) and `sort` (a list sort key such as `amount`) with `dir` (`asc`/`desc`, newest first when no sort). `update_custom_report` replaces the whole config, so send these back with any other change, or the table returns to the list's defaults. `display` is `table` (the default: each group's count, share bar and a Total row; split grids are heat-shaded) or `chart` (bars above the grid). For leads per campaign or per ad set, group by `campaign` or the ad set field. Field keys and operators come from `list_view_fields` for the same object (`contacts`, `companies`, `deals`). Build a "Won amount" KPI as `{label: "Won Amount", metric: "sum", field: "amount", f: [[{k: "status", o: "any", v: ["won"]}]]}` after checking the status field's operators. For a date range other than all time, `run_custom_report` returns `previousRange` and each KPI's `previous` value and `change` (percentage points for rates, else a fraction of `previous`), for "how did we do against last period". Only the creator (or a settings manager, for a shared report) can change or delete one. Report emails are personal: anyone who can open a report can have it emailed to themselves (never to someone else); the email shows the KPIs with the period before, the top 10 rows of the breakdown and a link, built as that member so it holds only what they may see, and it stops by itself when they can no longer open the report.

Website pages, clicks, campaigns and visitors are in the enum-one-visitor skill.

## Filters

- **Date range** (`range`): a preset such as `today`, `yesterday`, `this_week`, `last_week`, `this_month`, `last_month`, `quarter`, `last_quarter`, `year`, `last_year`, `12m`, `all`, or `d30` (30 days up to today) and `y7` (7 days up to yesterday). Or `from` and `to` as `YYYY-MM-DD`. Days are in the organization's timezone. Reports default to the last 90 days, website analytics to 30.
- **Pipeline** (`pipelineId`): pipeline and forecast use one pipeline (the member's usual one if left out; the answer lists the others). Win/loss covers all pipelines unless one is given.
- **Owners** (`owners`): deal owner ids, or `me`.
- **Website** (`websiteId`, from `list_websites`) and **internal traffic** (`internal`: `exclude` by default, `include` or `only`).

## Reading the numbers

- Weighted amount = amount × the deal's win probability. Amounts are in the organization's currency.
- Win rate = won ÷ (won + lost). Disqualified deals were never real deals and never count.
- Report the range the tool returned (`range.from`, `range.to`), not the one you asked for.
- Empty marketing reports usually mean the data source isn't connected yet: ad spend needs Meta ad accounts, website analytics a tracked website. Check with `get_connector_status`.
- Every answer has a `page` link to the same report in the app; share it when the member wants the chart.
