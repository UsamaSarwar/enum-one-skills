---
name: enum-one-workspace-setup
description: Use when an owner sets up a new ENUM One organization (setup checklist) or a member wants to change its general settings (name, currency, timezone, date format, URL slug, exchange rates) or its tags. Reads the current settings, proposes the changes, and applies them with the workspace and tag tools. Load the enum-one skill first.
---

# Set up the workspace

These settings shape every screen: dates and times show in the organization's **timezone** and **date format**, and amounts in its **currency**. Changing them needs a role that manages settings; `get_workspace_settings` and `list_tags` return `canManage`.

## 0. A new organization: the setup checklist

When an owner has just created an organization or asks "what's next?", call `get_setup_checklist`. It returns the six setup steps (Organization, Workspace, Plan, Connect, Team, Data), each `done`, `skipped` or `todo` with the tools that do it, the connectors and their state (`not_in_plan` on Free), and `setupUrl`, the step-by-step screen in the app. Walk the owner through the next `todo` step; the logo, Stripe Checkout and connector sign-ins happen in the app, so give them the link. `set_setup_status` with `finish` or `dismiss` hides Home's Finish Setting Up card; `reopen` brings it back. Both tools are for owners.

## 1. Read what is there

Call `get_workspace_settings`. It returns the name, slug and URL, currency, timezone (null means each member sees their own), date format, logos and exchange rates, plus `choices` for currencies and date formats.

## 2. General settings

`update_workspace_settings` takes only what changes:
- `name`: the organization's name, as members see it.
- `currency`: one of `choices.currencies`. Deals without their own currency use it.
- `timezone`: an IANA name such as `Asia/Dubai` or `Europe/London`. Use `local` to let each member see their own. Set it when the team works in one place, so everyone sees the same dates and times.
- `date_format`: one of `choices.dateFormats`.

Ask before guessing the timezone or currency. A company's country is a hint, not an answer.

Set the logo with `set_org_logo` (a link or base64 image).

## 3. Exchange rates

Deals can be in other currencies. To count them in totals, reports and customer value, the organization needs a rate per currency: `set_currency_rate` with the value of 1 unit of that currency in the organization's currency (org currency AED: `USD` → `3.6725`). Use rates the member gives you; if you suggest one, say it's approximate and where it came from. `remove_currency_rate` previews first.

## 4. URL slug

`change_org_slug` changes `one.enumdigital.com/<slug>`. **Old links and bookmarks stop working.** It always previews first; show the preview and get a clear yes before calling it again with `confirm: true`. Afterwards pass the new slug as `org` to every tool.

## 5. Tags

Tags are shared by contacts, companies and deals, and members filter lists by them.
- `list_tags`: every tag with its id, color, icon and how many records have it; `choices` lists colors and icons.
- `create_tag`: a name, optionally a color and icon. Without a color the next one in turn is used.
- `update_tag`: rename or recolor; records keep the tag.
- `delete_tag`: removes the tag from every record. It previews first with the record count; get a clear yes.

When setting up tags from scratch, propose a short list (5 to 10) of clear, non-overlapping names, show it, then create them. Don't duplicate what a field already holds (lifecycle stage, lead status, industry).

## Don't

- Don't change the slug, delete tags or remove rates without the member's yes to the preview.
- Don't change settings the member didn't ask about.
