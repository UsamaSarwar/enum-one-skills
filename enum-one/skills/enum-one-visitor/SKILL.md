---
name: enum-one-visitor
description: Use when looking at an ENUM One organization's website visitors through its MCP server - who visited, a visitor's journey, linking visitors to contacts, top pages, buttons and links clicked, and website campaigns. Load the enum-one skill first.
---

# ENUM One Visitor

ENUM One Visitor records what people do on the organization's tracked websites. Every tool needs the plan's Visitor suite and the role's `contacts.view`, the same as the Visitors, Analytics and Campaigns pages. Setting up websites and tracking is in the enum-one-website-tracking skill.

## Tools

| Tool | Use it to |
|---|---|
| `list_visitors` | Visitors seen in a date range, most recent first: identity when known, linked contact (with lifecycle stage and latest deal; `who: "linked"` lists only those); filter by `platform` (google, meta, linkedin…), `campaign`, `ad_group` and `ad`, first source and channel, location, device, visits, latest visit and its outcome. 50 per page. |
| `get_visitor` | One visitor's journey: every visit (source, campaign, click ids, landing page, engaged time, outcome, URL parameters, sections seen) and its events. |
| `link_visitor` | Link a visitor to an existing contact (`contact_id`), or create a contact from what they shared (`create_contact: true`). |
| `unlink_visitor` | Remove a wrong visitor ↔ contact link. |
| `report_campaigns` | One row per campaign of every channel (`platform` google, meta, website, whatsapp, other): spend, impressions, clicks, visits, leads, Sales Qualified, deals, won, revenue, cost per lead, ROAS. `sort` (spend by default, or name, leads, cpl, roas, …) and `dir` order the rows like the page's column headers. |
| `report_campaign_detail` | One campaign (`platform` + `key` from `report_campaigns`): the contacts it brought with their deals, and its visits by keyword, ad group, match type, placement, ad content, landing page or contact type, plus the campaign's aliases. |
| `set_campaign_alias` | Another name a Google Ads or Meta campaign goes by in the CRM (`alias`; `remove: true` with `confirm` to take it off): deals and imports with that campaign then count as its leads. Needs marketing.manage or settings.manage. |
| `report_web_pages` | The most visited pages. |
| `report_web_clicks` | Buttons and links clicked, named by where they are ("Header › Get Free Proposal"). |
| `report_web_overview` / `report_web_breakdown` | Totals and breakdowns (enum-one-insights). |
| `get_exclude_browser_link` / `reset_exclude_browser_link` | The link that marks a browser's visits Internal; resetting makes old links stop working (confirm first). |

## Filters

- **Date range:** `range` (`d30`, `this_month`, `last_week`, …) or `from` and `to` (`YYYY-MM-DD`), in the organization's timezone. Default: the last 30 days. `list_visitors` shows visitors seen in the range.
- **Website:** `website_id` from `list_websites`; all websites when left out.
- **Internal traffic** (offices, homes, excluded browsers): left out by default; `internal: "include"` or `"only"`.
- **URL parameters:** `url_params` like `[["gad_source", "is", "1"]]` (operators `is`, `is_not`, `contains`, `set`); all conditions match on the same visit.
- `list_visitors` also takes `sort` (`last` (default), `first`, `visits`, `pageviews`) with `dir` (`desc` default, `asc`), like the table's Sorted by, and `who` (identified, anonymous), `channel`, `outcome` (converted, form_started, clicked, engaged, bounced), `country`, `device`, `landing`, `campaign` and `query`. `channel`, `outcome`, `country`, `device`, `landing` and `campaign` take one value or a list (a visitor matching any of them counts), like the page's multi-select filters.

## Workflows

**Who came from the Google Ads campaign last week and became a lead?**
`report_campaigns` with `range: "last_week"` and `platform: "google"`, then `report_campaign_detail` with the row's `platform` and `key` for its contacts and deals; open a visitor with `list_visitors` (`campaign`, `who: "identified"`) and `get_visitor`.

**This visitor is our contact Sara**
`search_records` for Sara, then `link_visitor` with her `contact_id`. Her visits then show on the contact's journey, and an unknown Original Source is filled from her first visit.

## Rules

- Visitors are never deleted or edited here; only their link to a contact changes.
- IP addresses and URL parameters are personal data: share them only with the member who asked.
- Every answer has a `page_url` to the same view in the app.
