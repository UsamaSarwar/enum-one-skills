---
name: enum-one-data-migration
description: Use when moving data into ENUM One from another CRM (HubSpot, Attio, Pipedrive, Salesforce) or a spreadsheet, or exporting contacts, companies or deals as CSV, through its MCP server. Load the enum-one skill first.
---

# Moving data in and out of ENUM One

Imports and exports work as in Settings → Import & Export: as the member, with their role's **import** and **export** rights per object, and only on plans with CSV import. Every tool takes `org` (the slug from `list_orgs`).

## Tools

| Tool | Use it to |
|---|---|
| `preview_import` | Read a CSV before importing: columns, a suggested mapping, the fields rows can go into, the row count and the first rows. Imports nothing. |
| `start_import` | Import the CSV with a column mapping. Preview first (no `confirm`), then `confirm: true` with the `confirm_token`. Runs in the background. |
| `import_status` | Progress and result of an import: created, updated, skipped, failed, and the first problems by row. |
| `export_list` | A CSV of contacts, companies or deals (all, or matching filters) as a download link valid for an hour; over 5,000 rows it's emailed instead. |

## Steps for a move from another system

1. **Set up first.** Fields, option lists and deal pipelines must exist before rows can use them: compare the source's columns with `list_custom_fields`, `list_option_lists` and `get_pipelines` (or read `enum-one://org/config`), and add what's missing with the data model and pipeline skills.
2. **Companies, then contacts, then deals.** Contacts link to companies by a Company column (name or domain); deals link to contacts by Contact (Email) and to companies by Company. Import in that order so the links find their records.
3. **Map columns.** Call `preview_import` with the file's text, check `suggestedMapping`, and fill the gaps from `fields` (custom fields are `custom.<key>`; owners map by member email to Owner). Show the member the mapping and the sample rows.
4. **Duplicates.** `skip` (default) leaves matching records as they are; `update` fills them from the file. Contacts match by Meta lead id, then phone, then email; companies by domain, then name. Deals are always added.
5. **Import.** `start_import` without `confirm` gives the final preview and a `confirm_token`; after a yes, call again with the same inputs, `confirm: true` and the token.
6. **Check.** Poll `import_status` until `completed`, then compare its counts with the source's row count and with `list_records` totals. Report skipped and failed rows with their reasons.
7. **Activities** (notes, calls, meetings) aren't imported from CSV; add the few that matter with the activities tools.

## Terms

- Use HubSpot terms: deal, deal pipeline, deal stage, deal owner, amount, close date. A "lead" in the source is usually a contact in the Lead lifecycle stage.
- Lifecycle stages are set by ENUM One from deals and visits; import them only when the source tracks them.

## Pitfalls

- Up to 10,000 rows and about 900 KB of text per call: split bigger files and import them in parts.
- A field can take only one column. Columns you don't map are ignored.
- Link fields (a contact, company or deal) hold record ids and aren't imported from names.
- Plan limits on records apply: an import stops adding rows at the limit and says so in `import_status`.
- Never import into an organization the member didn't name, and never run the same file twice with `update` unless they asked.

## Example tasks

- "Import this HubSpot companies export." → `preview_import` (companies), map Name, Company Domain Name → domain, Industry; `start_import`; `import_status`.
- "Bring in my contacts spreadsheet and link them to their companies." → companies first if they're new, then contacts with the Company column mapped to Company.
- "Add these 40 deals to the Sales pipeline." → check stage names with `get_pipelines`, map Pipeline and Stage columns, import deals, then check totals with `list_records`.
- "Export every contact tagged VIP." → `export_list` type contact, `match: {tag: "VIP"}`, and give the member the link.
- "How did yesterday's import go?" → `import_status` without an id, then the one they mean.
