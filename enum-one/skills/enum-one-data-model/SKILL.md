---
name: enum-one-data-model
description: Use when shaping an ENUM One organization's data model through its MCP server - adding or changing custom fields on contacts, companies and deals, editing option lists (capture methods, platforms, touchpoint types, lead statuses, temperatures, deal contact roles, industries) or managing lead sources. Load the enum-one skill first.
---

# ENUM One: custom fields, lists and lead sources

ENUM One ships a full lead model: system fields, option lists and lead sources every organization starts with. Organizations add to it and rename or hide entries; they don't rebuild it. All changes need **`settings.manage`** (Manage Settings); any member can read.

## Custom fields

Fields live on **contacts**, **companies** or **deals**. Each has:

- a **key**, made from the label at creation (`Contract Renewal` → `contract_renewal`). Record values, filters, imports and the API use it. **The key and the type never change.** Pick the type with care; to change type, create a new field and archive the old one.
- a **label**, optional description, **section** on the record page and **shown by default** (a default for lists and forms; on the record page every field with a value shows).
- **options** for Dropdown (`select`) and Multiple Choice (`multi_select`).

Types: `text`, `long_text`, `number`, `currency`, `date`, `select`, `multi_select`, `checkbox`, `url`, `email`, `email_list` (up to 20 email addresses, such as a contact's other addresses), `phone`, `user` (a member), `contact`, `company`, `deal` (a link to a record).

Write an Email List value as an array of addresses or one string with commas between them; ENUM One lowercases them and drops repeats.

**System fields** come with every organization. They can be renamed and their options edited, never archived.

Fields are never deleted: `archive_custom_field` hides one and keeps the saved values; `restore_custom_field` brings it back.

| Tool | What it does |
|---|---|
| `list_custom_fields` | Fields with id, key, label, type, options, section; also field types and sections |
| `create_custom_field` | Adds a field |
| `update_custom_field` | Label, description, required, section, shown by default; `options` replaces the list, `addOptions` appends |
| `archive_custom_field` / `restore_custom_field` | Archive (preview, then `confirm: true`) or restore |
| `reorder_custom_fields` | Puts the fields you list first, in that order |

### About panel layout

On a record page's About panel every field with a value shows; empty fields fold under **Empty Fields**, and sections with nothing under **Empty Sections**. A **pinned** field shows even when empty. Pins and the order of fields and sections are one layout per org and object, the same for every member.

| Tool | What it does |
|---|---|
| `get_panel_layout` | Sections and fields in order, with which are pinned (any member) |
| `set_panel_layout` | `pin`/`unpin` keys, `field_order`, `section_order` (listed first, the rest keep their order) or `reset: true` (needs settings.manage) |

Before adding a field, call `list_custom_fields` for that object: the field (or a system field doing the same job) may already exist.

## Option lists

Editable lists: `capture_method`, `platform` (grouped by channel), `touchpoint_type` (grouped by category; Acquisition types are new enquiries and move a contact's Latest Source), `lead_status`, `temperature`, `deal_contact_role`.

`industry` (Industries) ships empty. Once an organization adds its own entries, Industry on companies becomes a dropdown whose value is the entry's name (records keep their text); renaming an entry renames it on the organization's companies. Until then Industry is free text.

Every entry has a **key** stored on records (never changes) and a label. ENUM One's entries can be renamed, hidden and moved; **locked** ones can be renamed but not hidden. Organizations add their own entries and can remove them; one that records use is hidden instead.

| Tool | What it does |
|---|---|
| `list_option_lists` | Lists with entries, parents (channels, categories) and flags |
| `update_option` | Rename (empty label = ENUM One's name) and/or hide or show |
| `move_option` | Moves an entry up or down |
| `add_option` | Adds the org's own entry; platforms need a channel `parent`, touchpoint types a category |
| `remove_option` | Removes an org-added entry (preview, then `confirm: true`) |
| `reset_option_list` | Back to ENUM One's defaults (preview, then `confirm: true`) |

Prefer renaming or hiding an existing entry over adding a near-duplicate.

## Lead sources

A source is where a lead came from: a platform or method (Google Ads, Referral, Walk-in), never a campaign name. Every source sits in a primary group (`organic_search`, `paid_search`, `organic_social`, `paid_social`, `ai_referrals`, `direct`, `referrals`, `email`, `other_campaigns`, `offline`). Contacts and deals have an Original Source (written once) and a Latest Source.

ENUM One's own sources (with a `catalogKey`) keep their group and can't be deleted, only renamed or archived; **Unknown** can't be archived.

| Tool | What it does |
|---|---|
| `list_lead_sources` | Sources with id, group, catalogKey and archived; also the groups |
| `create_lead_source` | Adds a source under a group |
| `update_lead_source` | Rename, or move an org-added source to another group |
| `archive_lead_source` / `restore_lead_source` | Archive (preview, then `confirm: true`) or restore |
| `reorder_lead_sources` | New order for every active source of one group |

## How to work

1. Read first (`list_custom_fields`, `list_option_lists`, `list_lead_sources`), then propose the change in plain words: names, types, where it shows.
2. Make the change and report what the tool returned, including new ids and keys.
3. Archiving, removing and resetting go through the preview. Show it to the member and wait for a yes before calling again with `confirm: true`.
