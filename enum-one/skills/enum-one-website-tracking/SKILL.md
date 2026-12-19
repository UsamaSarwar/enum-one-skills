---
name: enum-one-website-tracking
description: Use when connecting a website to ENUM One for visitor tracking through its MCP server - adding a website, getting its tracking snippet and the install prompt for a coding agent, choosing what the script tracks, consent and form capture, and marking office or home IP addresses as internal. Load the enum-one skill first.
---

# ENUM One: website tracking

ENUM One Visitor tracks visits, traffic sources, ad clicks, calls, WhatsApp clicks and form submissions on the organization's own websites, and links identified visitors to contacts. Changing websites needs `marketing.manage` (or `settings.manage`) and the plan's Visitor suite.

| Tool | What it does |
|---|---|
| `list_websites` | Websites with id, domains, site key, whether events arrive, settings, internal addresses |
| `create_website` | Adds a website (name and domain) |
| `get_website_tracking_code` | The snippet, and a prompt for the member's coding agent that installs it |
| `update_website` | Name, domains, Wait for Consent, form capture, contacts from identified visitors and their owner |
| `set_website_tracking` | What the script records on its own |
| `set_website_internal_addresses` | Replaces the internal IP list |
| `label_internal_address` | Marks one address as internal with a label ("Office"), or removes it |
| `pause_website` | Pause (preview, then `confirm: true`) or resume |
| `delete_website` | Owners only: delete a website with its visitors, visits and events (preview with counts, then `confirm: true`); `trash_contacts: true` also moves the contacts it created to Trash |

## Connect a website

1. `list_websites`: the site may already be there.
2. `create_website` with a name and the bare domain (`example.com`). Subdomains are included.
3. `get_website_tracking_code`. Give the member the `snippet` for every page's `<head>`. If they work with a coding agent, give them `agentPrompt`: it covers placement per framework, forms, buttons, consent and the checks to run.
4. Once the site is live, `list_websites` shows `receivingEvents: true`.

The site key (`ws_…`) in the snippet is public. ENUM One API keys (`ek_…`) never go in browser code.

## Settings

- **Wait for Consent** (`requireConsent`): the script stores and sends nothing until the site's cookie banner calls `enumOne('consent', true)`. Turn it on when the site's visitors must opt in to analytics.
- **Form capture** (`captureForms`): email, phone and name fields of submitted forms identify the visitor. Passwords, hidden and payment fields are never read.
- **Contacts from visitors** (`autoCreateContacts`, `defaultOwnerId`): an identified visitor who isn't a contact yet becomes a lead owned by that member.
- Changing consent, form capture or the `datalayer` switch changes the snippet: send the member the new one.

What the script records on its own (each can be switched off): `contact_clicks` (call, WhatsApp and email links), `cta` (buttons marked `data-enum-cta`), `form_start`, `outbound` (links to other sites), `downloads`, `engagement` (engaged time and scroll). `datalayer` reads Google Tag Manager events and is off by default.

## Internal traffic

Visits from the team's own addresses are kept but flagged Internal, and reports leave them out by default. Ask the member for their office and home IP addresses; changing the list re-flags visits already recorded. `set_website_internal_addresses` replaces the whole list, so read it first.

## Remove a website

- `pause_website` stops recording and keeps everything; the member can turn it back on.
- `delete_website` (owners only) removes the website for good with its visitors, visits, events and settings. Call it first without `confirm` for the counts, and ask the member whether the contacts the website created stay (default) or go to Trash (`trash_contacts: true`; restorable in the app). Touchpoints on contacts stay either way.

## Check the data

`report_web_overview` and `report_web_breakdown` (see the enum-one-insights skill) show what the website records.
