---
name: enum-one-views
description: Use when creating or changing saved views of ENUM One's contacts, companies or deals lists through its MCP server - columns, filters, sort, table or board layout, sharing, pinning and the view a list opens with. Load the enum-one skill first.
---

# ENUM One: saved views

A saved view is a named copy of a list's state: columns, filters, sort, table or board. Lists: `contacts`, `companies`, `deals`.

Every view has a type: a **Table** view (`view: "table"`, the default) or a **Board** (Kanban) view (`view: "board"`). A Table and a Board view may share a name; the list's layout switch then moves between the two. Views made before view types exist as both.

- **Personal** views: any member makes and changes their own.
- **Shared** views (`shared: true`) are seen by the whole organization. Making or changing one needs `settings.manage`.
- **Pins** and the **default view** are per member: they change only that member's lists.

| Tool | What it does |
|---|---|
| `list_saved_views` | Views of a list with config, pinned, default and a link |
| `list_view_fields` | Column keys and filter fields (kind, operators, option values) for a list |
| `create_saved_view` | Saves a new view, pinned for the member |
| `update_saved_view` | Rename, share or unshare, or replace the config |
| `delete_saved_view` | Delete (preview, then `confirm: true`) |
| `pin_saved_view` | Pin or unpin in the member's views bar |
| `set_default_view` | The view a list opens with (`id: null` = the full list) |

## Building a config

Call `list_view_fields` first and use only keys it returns. Every value in `config` is a string.

| Key | Meaning |
|---|---|
| `cols` | Visible columns in order, comma separated. The name column is always first; `-` means name only. Every field is a column: the record's own keys, and every field of a linked record as `<relation>.<key>` (`company.industry`, `deal.lead_status`, `contact.first_seen_at`, `company.custom.icp_tier`). Call `list_view_fields` for the exact keys. |
| `f` | Filters as JSON: a list of groups, each a list of `[field, operator, value?]`. All conditions in a group must match (AND); a record matches when any group does (OR). |
| `sort`, `dir` | A sortable column key, and `asc` or `desc` |
| `view`, `group` | The view type, `table` or `board` (a new view without it is a Table view; an update without it keeps the type); the board's column field (deals: stage) |
| `pipeline` | Deals only: a pipeline id, or `all` (table only) |
| `owner`, `tag`, `q` | Owner ids (`me` = whoever views), tag ids, search text |
| `w`, `lbl` | Column widths `email:220,phone:140`; column labels as a JSON object |
| `size`, `pin` | Rows per page (25, 50, 100, 250, 500); columns kept in place while scrolling (0–3) |

Example, "my leads created in the last 30 days, newest first":

```json
{
  "owner": "me",
  "f": "[[[\"lifecycle_stage\",\"any\",[\"lead\"]],[\"created_at\",\"last_days\",\"30\"]]]",
  "sort": "created_at",
  "dir": "desc",
  "view": "table"
}
```

Use `me` instead of the member's own id in shared views, so the view works for everyone.

## Changing a view

`config` in `update_saved_view` replaces the whole saved config. Read the current one with `list_saved_views`, change only what the member asked for, and send it all back. Open the view's `url` to check it looks right.
