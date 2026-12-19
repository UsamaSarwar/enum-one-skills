---
name: enum-one-crm
description: Use when finding, reading, creating or changing contacts, companies and deals in ENUM One through its MCP server, including moving deals between deal stages, tagging, linking, reassigning owners, deleting, restoring and merging duplicates. Load the enum-one skill first.
---

# ENUM One CRM records

You work with three record types: **contact**, **company** and **deal**. You act as the member, so you see and change only what their role allows. Every tool takes `org` (the slug from `list_orgs`).

## Tools

| Tool | Use it to |
|---|---|
| `search_records` | Find a record by name, email, domain or deal name. Start here when the member names a record. |
| `list_records` | List records with filters: text, owner (`me`, a name, `none`), tag; lifecycle stage for contacts; pipeline, deal stage and status (open, won, lost, disqualified) for deals. Paged, with a total. |
| `get_record` | Read one record: every property with a value, linked records, tags. Deals add pipeline, deal stage, status, win probability and weighted amount. |
| `describe_record_fields` | The property keys, types, options and tags of a record type. Call it before you create or update. |
| `list_deal_stages` | Pipelines, deal stages (with kind and probability) and the closed lost, disqualification and won reasons. |
| `create_record` | Create a contact, company or deal. Checks contacts and companies for duplicates first. |
| `update_record` | Set one or more properties. `null` clears a value. |
| `reassign_owner` | Give up to 50 records to another member. |
| `set_co_owners` | Share records with co-owners (`co_owners` replaces, `add`/`remove` change; up to 10 per record). Roles scoped to their own records cover records they co-own, and the `owner` filter matches co-owners. |
| `set_record_tags` | Add or remove tags. |
| `link_records` / `unlink_records` | Contact ↔ company (with `primary`), deal ↔ contact, deal ↔ company. |
| `move_deal` | Move a deal to another deal stage or pipeline, with a reason for closed lost or disqualified. |
| `delete_record` / `restore_record` | Move a record to the trash, or bring it back. |
| `merge_records` | Merge a duplicate contact or company into the one to keep. |

Every answer carries `url` links into the app. Give them to the member so they can open the record.

## Workflows

**Add a lead with their company and a deal**
1. `search_records` with their email or name, to avoid a duplicate.
2. `create_record` type `contact` with `properties` like `{"name": "Sara Ali", "email": "sara@alwaha.test", "job_title": "CFO"}`. If the org's Create a Deal for New Contacts automation is on, the answer includes `automationDeal`: don't create a second deal.
3. `search_records` for the company; create it if missing (`{"name": "Al Waha", "domain": "alwaha.test"}`).
4. `link_records` from the contact to the company with `primary: true`.
5. If no deal was opened: `list_deal_stages`, then `create_record` type `deal` with `pipeline`, `stage`, `properties` (`name`, `amount`, `close_date`) and `link_to` the contact and company.

**Update a deal after a call**
`get_record` the deal, `update_record` with what changed (`amount`, `close_date`, `next_step`, `temperature`, `lead_status`), then `move_deal` if it moved forward. Log the call with the enum-one-activities skill.

**Close a deal**
- Closed won: `move_deal` with the pipeline's won stage.
- Closed lost or disqualified: ask the member why, then `move_deal` with `reason` from `list_deal_stages` (`closedLostReasons` or `disqualificationReasons`) and an optional `reason_note`. Some stages give a default reason by themselves.
- If the answer has `fieldsToFill`, ask the member for those values and set them with `update_record`.

**Clean up duplicates**
1. `search_records` or `list_records` to find both records, `get_record` each.
2. `merge_records` without `confirm`: show the member the preview and the `differences`, and ask which values to keep.
3. Call again with `use_values_from_merged` (the keys to take from the duplicate) and no `confirm` to get the final preview and its `confirm_token`, then once more with the same inputs, `confirm: true` and that token.

## Rules and gotchas

- **Property keys.** Use the keys from `describe_record_fields` (`job_title`, `amount`, `custom.budget`). Labels work too. Choice fields take an option's value or label. Owner and other member fields take a name, email, id or `me`.
- **Read-only properties** (lifecycle stage of companies, latest source, first-touch fields, created by…) are set by ENUM One. Don't try to set them.
- **A contact needs an email or a phone number.** Contacts take `name`, which is split into first and last name.
- **Lifecycle stage** moves forward on its own from deals and visits. Only admins move a contact back or to Former Customer.
- **Original Source and Original Campaign are set once.** After that only settings managers can change them.
- **Duplicates.** When `create_record` answers `created: false` with `duplicates`, nothing was created. Show the matches. Update the existing record, or create again with `allow_duplicate: true` only if the member says it's someone new. A company's domain is unique: a same-domain company can't be created.
- **Deal stage and pipeline** aren't properties: use `move_deal`. Closed lost and disqualified need a reason; never make one up.
- **Destructive tools** (`delete_record`, `merge_records`): call without `confirm` first, show the preview, and call with `confirm: true` only after a clear yes. Deleting moves to the trash (`restore_record` brings it back); a merge can't be undone here.
- **Amounts** are in the deal's currency, else the org's. Weighted amount = amount × win probability.
- **Dates** are `YYYY-MM-DD`; times shown are in the org's timezone.
- If a tool says the role doesn't allow something, tell the member to ask an admin. Don't retry another way.

## Example requests

- "Find everyone at Al Waha and who owns them." → `search_records` "Al Waha", `get_record` the company.
- "Show my open deals closing this month." → `list_records` type `deal`, `owner: "me"`, `status: "open"`, `sort: "close_date"`, `direction: "asc"`, then filter by close date.
- "Mark the Al Waha renewal as lost, they went with a competitor." → `search_records`, `list_deal_stages`, `move_deal` with the Lost stage and the matching reason.
- "Tag all contacts from the Dubai expo as Expo 2026." → `bulk_tag_records` type `contact` with `match` (a query, tag or saved view), preview, then `confirm: true`.
- "Give Omar's deals to Priya." → `list_records` type `deal`, `owner: "Omar"`, then `reassign_owner` with the ids and `owner: "Priya"`.
- "Let Sara work the Al Waha deal with Omar." → `search_records` "Al Waha", then `set_co_owners` type `deal` with the id and `add: ["Sara"]`.

## Deal extras

| Tool | Use it to |
|---|---|
| `set_won_reason` | Say why a closed won deal was won (from `wonReasons` in `list_deal_stages`), or clear it with `null`. Only won deals take one. |
| `create_proposal_link` / `list_proposal_links` | Make a tracked link to a proposal for one of a deal's contacts; each open logs Proposal Viewed and tells the member. List a deal's links with their views. |
| `follow_deal` / `unfollow_deal` / `list_deal_followers` | Follow a deal (the member, or a teammate by name) to get its stage changes, wins, losses and repeat enquiries. |
| `set_deal_contact_roles` | A linked contact's roles on a deal (Buyer, Decision Maker, Champion…). Replaces the list; `[]` clears. Link the contact first. |
| `get_deal_stage_history` | Every stage the deal has been in, who moved it and when. |
| `get_source_history` / `undo_source_change` / `set_source_locked` | A contact's or deal's source changes; settings managers undo the newest change of a field or lock the Latest Source. |
| `get_engagement` | Last contacted, last and next activity, times contacted, customer value (contacts), lead response time and time in stage (deals). |
| `find_duplicates` | Existing contacts or companies with the same email, phone, name or domain. |
| `set_channel_consent` | A contact's WhatsApp, email, SMS or call consent: `opt_in`, `opt_out` or `null`. |

Win probability (`probability`), Actual Close Date (`closed_at`, closed deals only) and the phone statuses (`phone_status`, `mobile_phone_status`) are ordinary properties: set them with `update_record`. Email status is set by ENUM One from send results.

## Bulk changes

`bulk_update_records`, `bulk_tag_records` and `bulk_delete_records` work like the list's bulk actions, on up to 2,000 records:
- Target either `ids`, or `match`: list filters (`q`, `owner`, `tag`, `stage`, `pipeline` for deals, the filter builder `f`, or a `saved_view_id`). `match` needs at least one filter.
- Call without `confirm` first: the answer has the `count` and some names. Show them, and call again with `confirm: true` only after a clear yes.
- `bulk_update_records` sets one property (`key`, `value`; `owner_id` changes owners). Names, emails, domains and read-only properties can't be set in bulk.
- Records the role can't change are skipped; the message says how many changed.
- Every answer carries `undo`. If the member wants it back, pass that object as is to `undo_bulk_action`.

## Touchpoints

A touchpoint is an enquiry or interaction of a contact (a form, a WhatsApp message, a Meta lead, a walk-in).
- `list_touchpoints` with `contact_id` or `deal_id`: enquiries, newest first; `log: true` adds what ENUM One logs itself (calls, emails, messages, stage moves, visits, link clicks).
- `log_touchpoint` (enum-one-activities) logs one by hand.
- Touchpoints are never deleted. A wrong one is voided with `void_touchpoint` and a reason (it stays listed and stops counting for Latest Source); `restore_touchpoint` undoes that.
- Only the note and owner change afterwards: `update_touchpoint`.
