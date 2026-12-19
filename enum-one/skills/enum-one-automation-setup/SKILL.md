---
name: enum-one-automation-setup
description: Use when setting up an ENUM One organization's automations through its MCP server - Create a Deal for New Contacts, Track Engagement (tracked links and email opens), notification defaults and the member's own notifications, and email templates; also to check whether the organization's email server is set up. Load the enum-one skill first.
---

# ENUM One: automations, notifications and email templates

Any member can read these settings. Who can change what:

| Setting | Who can change it |
|---|---|
| Create a Deal for New Contacts, Track Engagement | `settings.manage` |
| Organization notification defaults | `settings.manage` |
| The member's own notifications, digest and message sound | Any member, for themselves |
| Personal email templates | Any member |
| Shared email templates | `settings.manage` |
| Email server (Settings → Email) | `set_notification_email_server` (with its password, preview first) |

## Create a Deal for New Contacts

While it's on, every new contact of the chosen kinds gets a deal: named after the contact, owned by its owner, in the chosen pipeline and open stage, linked to the contact and its primary company. A contact that already has a deal gets no new one.

- **Origins**: which new contacts it runs for: `manual` (added by a member), `website`, `whatsapp`, `api`, `import`. Imports are off by default, so a large import doesn't open a deal per row.
- **Starting stage per capture method** (`captureStages`): an answered inbound call can start further along than a web form. `null` brings back ENUM One's defaults.

| Tool | What it does |
|---|---|
| `get_automations` | Both automations, the pipelines with their open stages, the origins and capture methods to choose from |
| `set_deal_for_new_contact` | Changes it; pass only what changes |
| `set_engagement_tracking` | Tracked links on or off, email opens on or off (opens need links) |
| `set_campaign_field_rules` | Fill Fields from Campaigns: rules "when the campaign or ad set contains these words, set this dropdown or multiple choice deal field to this option" (`sources`: `campaign`, `latest_campaign`, `custom.<text field>`; `rules` replaces the list) |
| `apply_campaign_field_rules` | Applies those rules to existing deals (preview count first, then `confirm: true`) |

Call `get_automations` first and use the ids it returns. A stage must be an **open** stage of the pipeline.

## Track Engagement

With links on, links in CRM emails and WhatsApp replies are tracked: a click logs Link Clicked on the contact, and a proposal link logs Proposal Viewed and tells the person who shared it. Email opens add a tracking pixel and are off by default. Contacts marked Do Not Contact are never tracked.

## Notifications

Each event (a deal is assigned, a deal is closed won, a task is due, a website visitor becomes a lead, …) goes to channels `in_app` and `email`. The organization sets defaults; each member can override them for themselves.

| Tool | What it does |
|---|---|
| `get_notification_settings` | Events with the org default and the member's own setting, plus their digest and message sound |
| `set_notification_defaults` | Org defaults; pass changes as `{event, channel, on}` |
| `set_my_notifications` | The member's own: `on`, `off` or `default` per event and channel, daily digest and hour, message sound |

## Email templates

Templates are plain text with merge fields such as `{{contact.first_name}}`, `{{company.name}}` and `{{sender.name}}`. `list_email_templates` returns the merge fields. Empty fields become blank, so write sentences that still read well without them.

| Tool | What it does |
|---|---|
| `list_email_templates` | Templates the member can use, with `mine` and `shared` |
| `create_email_template` / `update_email_template` | Add or change one |
| `delete_email_template` | Delete one (preview, then `confirm: true`) |

## Email server

`get_email_server_status` says whether the organization's own SMTP server for notification emails is set up, its sender and the last test. It never shows the password. To set it up or change it, send the member the `page` link.
