---
name: enum-one-configuration
description: Use when configuring an ENUM One organization's connectors and settings over its MCP server beyond pipelines, fields and team (the notification email server, WhatsApp numbers, email mailboxes, Meta Lead Ads, Conversions API and ad spend, Google Ads spend and offline conversions, calendar accounts, website conversion events, webhook retries, the logo, the audit log) or the member's own account and preferences (email, password, photo, devices, MCP keys, AI apps, theme, name, timezone, Home widgets, sidebar counts). Load the enum-one skill first.
---

# ENUM One configuration

These tools change the same settings as the cards in Settings, Connectors and Account, with the same plan and role checks as the app. When a member's plan doesn't include a module, or their role can't change a setting, the tool answers in one sentence why. Say that, and don't try another way. Every tool takes `org`.

Everything a member does on these pages works here, connecting included. Secrets are write-only: you can save a password or token, but no tool ever returns one. Leaving a secret out keeps the one that's saved. Use only secrets the member gave you for this, and never repeat them back. Destructive tools and every credential or connection change first return a `preview`. Show it to the member, and call again with `confirm: true` only once they agree.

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
| `set_notification_email_server` | Save the server: host, port, username, `password`, From address and name (preview first). |
| `send_test_notification_email` / `remove_notification_email_server` | Test it, or go back to ENUM One's server (preview first). |
| `get_whatsapp_settings` | List WhatsApp numbers with their status and settings. |
| `connect_whatsapp_number` | Connect a number (preview first): `baileys` links the phone's WhatsApp app with a pairing code (`pairing_phone`) or a QR image; `cloud_api` takes the Meta Phone Number ID, Business Account ID and token; `evolution` a provider channel. |
| `get_whatsapp_link_code` | A fresh pairing code or QR for a number waiting to be linked, and its status. |
| `update_whatsapp_number` | Set the label, auto-create leads, lead owner, read receipts and `syncListsWithTags` (WhatsApp Business numbers only; `whatsappBusiness` in `get_whatsapp_settings`). |
| `sync_whatsapp_number` | Pull recent chats, names and photos (`chats`), or sync lists with tags (`lists`). |
| `disconnect_whatsapp_number` | Log a number out (chats stay, read-only), or with `delete_data: true` delete it with its chats and files (preview first). |
| `set_whatsapp_number_enabled` | Pause a number (preview first) or turn it back on. |
| `get_mailbox_settings` | List the mailboxes the member can see. |
| `connect_mailbox` | Connect a Gmail, Outlook, Zoho or other IMAP/SMTP mailbox with its password or app password; both servers are tested first. `test_only: true` only tests. |
| `update_mailbox_connection` | Change a mailbox's servers or passwords (tested first). |
| `update_mailbox` | Set the label, From name, auto-create leads, lead owner, signature and Sync Read Status (`syncReadState`). |
| `set_mailbox_enabled` / `sync_mailbox` / `delete_mailbox` | Pause or resume, read new mail now, remove (preview first). |
| `get_meta_settings` | Read Facebook Pages, Conversions API settings (no token) and ad accounts. |
| `update_meta_page` / `remove_meta_page` / `retry_meta_leads` | Turn a Page's leads on or off and set their owner, remove a Page, fetch failed leads again. |
| `get_meta_chat_settings` / `set_meta_chat_channel` | See which Pages send their Messenger chats, and their linked Instagram accounts' DMs, to the Inbox, and turn either on or off (`channel` messenger or instagram). `available: false` means the chats aren't available on ENUM One yet. Connect Pages with `get_connect_link` (messenger or instagram). |
| `set_meta_conversions_api` | Set the dataset, access `token` (preview first), test code, events and deal stage mappings. |
| `send_meta_conversions_test` / `retry_meta_conversions` | Send a test event, resend failed events. |
| `list_available_meta_ad_accounts` / `add_meta_ad_accounts` / `remove_meta_ad_account` / `sync_meta_ad_spend` | Choose which ad accounts' spend feeds Reports → Ad Performance. |
| `get_google_ads_settings` | Whether Google Ads is connected, its ad accounts and offline conversion settings. Connect with `get_connect_link` (google_ads). |
| `list_available_google_ads_accounts` / `add_google_ads_accounts` / `remove_google_ads_account` / `sync_google_ads_spend` | Choose which Google Ads accounts' campaign spend feeds Reports → Ad Performance. |
| `list_google_ads_conversion_actions` / `create_google_ads_conversion_actions` / `set_google_ads_conversions` / `retry_google_ads_conversions` | Send New Lead, Sales Qualified and Deal Won back to Google Ads conversion actions (type Import from clicks). |
| `disconnect_google_ads` | Forget the Google sign-in; spend already read stays. Takes `confirm`. |
| `disconnect_calendar_account` | Disconnect one of the member's own calendar accounts (preview first). To list, sync and share calendars, use `list_calendars`, `set_calendar_sync`, `share_calendar` and `sync_calendar` (enum-one-calendar). |
| `list_website_events` / `set_website_conversion_event` | See a website's custom events and choose which count as conversions. |
| `retry_webhook_delivery` | Send a failed webhook delivery again (ids from `list_webhooks`). |
| `set_org_logo` / `remove_org_logo` | Set the light or dark mode logo from a link or base64, or remove it (preview first). |
| `list_audit_log` | Read security and settings changes, filtered by words, type, who and dates. |
| `get_my_preferences` | Read the member's name, theme, timezone, Home widgets and sidebar counts. |
| `set_my_appearance` / `set_my_profile` | Change the theme and how the deal board shows stage win probability (`board_probability`: both, percent, bar, none), or name and timezone. |
| `set_home_widgets` / `set_sidebar_counts` | Hide or reorder Home widgets, and choose which sidebar modules show counts. |
| `get_my_account` | The member's email, photo, signed-in devices, MCP keys and connected AI apps. |
| `change_my_email` / `change_my_password` | Start an email change (confirmation link by email), or change the password with the current one; other devices are signed out, this app stays connected. Preview first. |
| `set_my_photo` / `remove_my_photo` | Profile photo from a link or base64 (up to 2 MB), or remove it. |
| `sign_out_devices` / `create_mcp_key` / `revoke_mcp_key` / `disconnect_ai_app` | Sign out a device or all others, make an MCP key (shown once), revoke one, disconnect an AI app. Preview first. |
| `get_connect_link` | The sign-in link for Google or Outlook Calendar, Facebook (Lead Ads, Messenger, Instagram) or Google Ads. The member opens it signed in to ENUM One and approves access there. |

Sign-ins at Google, Microsoft and Facebook happen on their own pages: send the member the `get_connect_link` link. Everything else is done here.

Websites, API keys and webhooks are in enum-one-integrations, and pipelines, fields, lists, tags, templates, automations and notifications are in their own skills.

## Workflows

**Set up notification email**
1. `get_email_server_status`.
2. `set_notification_email_server` with host, port, username, the password the member gives you and the From address and name. Show the preview, then call again with `confirm: true`.
3. `send_test_notification_email`, and read the result back to the member.

**Route new WhatsApp leads to a rep**
`get_whatsapp_settings`, then `update_whatsapp_number` with `autoCreateContacts: true` and `defaultOwner` set to the rep's name or email.

**Send deal outcomes to Meta**
1. `get_meta_settings` and `get_pipelines` (stage ids). If no access token is saved, ask the member for it and pass it as `token`.
2. `set_meta_conversions_api` with `datasetId`, `enabled: true`, the events to send, and `stages` such as `{"<proposal stage id>": "Proposal"}`.
3. `send_meta_conversions_test`. A failure says what Meta answered.

**Send Google Ads conversions**
1. `get_google_ads_settings`. If not connected, send the member the `get_connect_link` (google_ads) link to sign in with Google, then `add_google_ads_accounts`.
2. `list_google_ads_conversion_actions` for the account: every action with its type; only `uploadable: true` ones can receive conversions. If the events have none, say so, then `create_google_ads_conversion_actions` with the events (it creates "ENUM One – New Lead" and the others in the ad account, and returns suggested ids).
3. `set_google_ads_conversions` with `enabled: true`, `customerId` and the events, such as `{"won": {"on": true, "conversionActionId": "<id>"}}`.

**Connect a WhatsApp number**
1. Ask how: the phone's WhatsApp app (`baileys`), the Cloud API (`cloud_api`, needs the Meta ids and token) or a provider channel.
2. For the phone app, ask for its number and call `connect_whatsapp_number` with `pairing_phone`; after `confirm: true` it returns a `pairingCode`. The member types it on the phone (WhatsApp → Linked devices → Link with phone number instead). Without a number you get a QR image instead.
3. `get_whatsapp_link_code` until `status` is connected (it also gives a fresh code), then `update_whatsapp_number` for the lead settings.

**Connect a mailbox**
1. Ask for the provider, the address, and the password (Gmail, Outlook and Zoho with 2-step sign-in need an app password; the provider's hint is in the tool description).
2. `connect_mailbox` with `test_only: true`, and read the IMAP and SMTP results back.
3. When both are accepted, call it again without `test_only`, then with `confirm: true`. Its recent mail starts coming in.
