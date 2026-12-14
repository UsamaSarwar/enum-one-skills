---
name: enum-one-configuration
description: Use when configuring an ENUM One organization's connectors and settings over its MCP server beyond pipelines, fields and team (the notification email server, WhatsApp numbers, email mailboxes, Meta Lead Ads, Conversions API and ad spend, Google Ads spend and offline conversions, calendar accounts, website conversion events, webhook retries, the logo, the audit log) or the member's own preferences (theme, density, name, timezone, Home widgets, sidebar counts). Also says what can only be done in the app. Load the enum-one skill first.
---

# ENUM One configuration

These tools change the same settings as the cards in Settings, Connectors and Account, with the same plan and role checks as the app. When a member's plan doesn't include a module, or their role can't change a setting, the tool answers in one sentence why. Say that, and don't try another way. Every tool takes `org`.

Secrets are write-only: you can save a password or token, but no tool ever returns one. Leaving a secret out keeps the one that's saved. Destructive tools first return a `preview`. Show it to the member, and call again with `confirm: true` only once they agree.

## Who can change what

| Area | Plan flag | Who |
|---|---|---|
| Notification email server, logo, audit log | — | settings.manage |
| WhatsApp number settings | WhatsApp Inbox | marketing.manage or settings.manage |
| Shared mailboxes | Email Mailboxes | marketing.manage or settings.manage |
| Personal mailboxes | Email Mailboxes | their owner only |
| Meta Pages, Conversions API, ad accounts | Visitor, Campaigns & Connect | marketing.manage or settings.manage |
| Google Ads accounts, offline conversions | Visitor, Campaigns & Connect | marketing.manage or settings.manage |
| Website conversion events | Visitor, Campaigns & Connect | marketing.manage or settings.manage (any member can read the events) |
| Webhook retries | Webhooks | settings.manage |
| Own calendar accounts, own preferences | Calendar Sync (calendars only) | the member themselves |

`list_orgs` shows the areas the member's role can change (`canManage`).

## Tools

| Tool | Use it to |
|---|---|
| `get_email_server_status` | Read the notification email server (no password). |
| `set_notification_email_server` | Change host, port, username, From address and name of a saved server. The password is entered in ENUM One only. |
| `send_test_notification_email` / `remove_notification_email_server` | Test it, or go back to ENUM One's server (preview first). |
| `get_whatsapp_settings` | List WhatsApp numbers with their status and settings. |
| `update_whatsapp_number` | Set the label, auto-create leads and lead owner. |
| `set_whatsapp_number_enabled` | Pause a number (preview first) or turn it back on. |
| `get_mailbox_settings` | List the mailboxes the member can see. |
| `update_mailbox` | Set the label, From name, auto-create leads and lead owner. |
| `set_mailbox_enabled` / `sync_mailbox` / `delete_mailbox` | Pause or resume, read new mail now, remove (preview first). |
| `get_meta_settings` | Read Facebook Pages, Conversions API settings (no token) and ad accounts. |
| `update_meta_page` / `remove_meta_page` / `retry_meta_leads` | Turn a Page's leads on or off and set their owner, remove a Page, fetch failed leads again. |
| `set_meta_conversions_api` | Set the dataset, test code, events and deal stage mappings. The access token is entered in ENUM One only. |
| `send_meta_conversions_test` / `retry_meta_conversions` | Send a test event, resend failed events. |
| `list_available_meta_ad_accounts` / `add_meta_ad_accounts` / `remove_meta_ad_account` / `sync_meta_ad_spend` | Choose which ad accounts' spend feeds Reports → Ad Performance. |
| `get_google_ads_settings` | Whether Google Ads is connected, its ad accounts and offline conversion settings. Signing in with Google happens in the app. |
| `list_available_google_ads_accounts` / `add_google_ads_accounts` / `remove_google_ads_account` / `sync_google_ads_spend` | Choose which Google Ads accounts' campaign spend feeds Reports → Ad Performance. |
| `list_google_ads_conversion_actions` / `create_google_ads_conversion_actions` / `set_google_ads_conversions` / `retry_google_ads_conversions` | Send New Lead, Sales Qualified and Deal Won back to Google Ads conversion actions (type Import from clicks). |
| `disconnect_google_ads` | Forget the Google sign-in; spend already read stays. Takes `confirm`. |
| `disconnect_calendar_account` | Disconnect one of the member's own calendar accounts (preview first). To list, sync and share calendars, use `list_calendars`, `set_calendar_sync`, `share_calendar` and `sync_calendar` (enum-one-calendar). |
| `list_website_events` / `set_website_conversion_event` | See a website's custom events and choose which count as conversions. |
| `retry_webhook_delivery` | Send a failed webhook delivery again (ids from `list_webhooks`). |
| `remove_org_logo` | Remove the light or dark mode logo (preview first). |
| `list_audit_log` | Read security and settings changes, filtered by words, type, who and dates. |
| `get_my_preferences` | Read the member's name, theme, density, timezone, Home widgets and sidebar counts. |
| `set_my_appearance` / `set_my_profile` | Change theme, density and how the deal board shows stage win probability (`board_probability`: both, percent, bar, none), or name and timezone. |
| `set_home_widgets` / `set_sidebar_counts` | Hide or reorder Home widgets, and choose which sidebar modules show counts. |

Passwords and access tokens are never taken over chat: the member enters them in ENUM One (give the page link). Connecting, syncing, disconnecting or deleting a WhatsApp number is also done in ENUM One (Connectors → WhatsApp).

Websites, API keys and webhooks are in enum-one-integrations, and pipelines, fields, lists, tags, templates, automations and notifications are in their own skills.

## Workflows

**Set up notification email**
1. `get_email_server_status`.
2. If no server is saved, send the member to Settings → Notification Email in ENUM One to enter it with its password. To change host, port, username or the From address and name of a saved one, use `set_notification_email_server`.
3. `send_test_notification_email`, and read the result back to the member.

**Route new WhatsApp leads to a rep**
`get_whatsapp_settings`, then `update_whatsapp_number` with `autoCreateContacts: true` and `defaultOwner` set to the rep's name or email.

**Send deal outcomes to Meta**
1. `get_meta_settings` and `get_pipelines` (stage ids). If no access token is saved, the member pastes it in ENUM One (Connectors → Meta Lead Ads) first.
2. `set_meta_conversions_api` with `datasetId`, `enabled: true`, the events to send, and `stages` such as `{"<proposal stage id>": "Proposal"}`.
3. `send_meta_conversions_test`. A failure says what Meta answered.

**Send Google Ads conversions**
1. `get_google_ads_settings`. If not connected, the member signs in with Google in ENUM One (Connectors → Google Ads) first, then `add_google_ads_accounts`.
2. `list_google_ads_conversion_actions` for the account: every action with its type; only `uploadable: true` ones can receive conversions. If the events have none, say so, then `create_google_ads_conversion_actions` with the events (it creates "ENUM One – New Lead" and the others in the ad account, and returns suggested ids).
3. `set_google_ads_conversions` with `enabled: true`, `customerId` and the events, such as `{"won": {"on": true, "conversionActionId": "<id>"}}`.

## Only in the app

Send the member the `page` link for:
- Connecting a WhatsApp number (scan a QR code on the phone).
- Connecting a mailbox or changing its mail server and password (both servers are tested while connecting).
- Connecting Facebook Pages, Google Ads or a Google or Microsoft calendar (sign-in with that service).
- Uploading a logo, a profile photo or a CSV import, and downloading an export.
- Changing email, password, sessions or connected AI apps (Account).
- Anything in Platform Admin.
