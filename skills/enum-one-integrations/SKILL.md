---
name: enum-one-integrations
description: Use when connecting other systems to an ENUM One organization through its MCP server - creating and revoking REST API keys, setting up and testing webhooks, and checking the status of WhatsApp, email mailboxes, calendars and Meta Lead Ads. Load the enum-one skill first.
---

# ENUM One: API keys, webhooks and connectors

API keys and webhooks need `settings.manage` and the plan's REST API and webhooks. Connector status is read only.

## API keys

The REST API is at `https://one.enumdigital.com/api/v1` (reference at `/docs/api`). Requests send `Authorization: Bearer <key>`.

| Tool | What it does |
|---|---|
| `list_api_keys` | Keys with name, prefix, read or write, last used, revoked |
| `create_api_key` | Creates a key and returns it once |
| `revoke_api_key` | Revokes a key for good (preview, then `confirm: true`) |

- Name each key after the tool that uses it, one key per tool, so one can be revoked without breaking the others.
- Use `write: false` when the tool only reads.
- **The key is shown once.** Give it to the member with the warning, tell them to keep it in a secret manager or environment variable, and never repeat it later in the conversation, write it into files or put it in browser code.

## Webhooks

ENUM One posts JSON to an https URL when records change: `contact.created`, `deal.stage_changed`, `activity.created` and so on (`list_webhooks` lists them all). Each delivery is signed with HMAC SHA-256 in the `Enum-Signature` header; failed deliveries are retried with backoff.

| Tool | What it does |
|---|---|
| `list_webhooks` | Endpoints with events, on/off and the latest deliveries |
| `create_webhook` | Adds an endpoint and returns its signing secret once |
| `update_webhook` | URL, events, description, or `enabled: false` to pause |
| `delete_webhook` | Deletes an endpoint and its log (preview, then `confirm: true`) |
| `send_test_webhook` | Sends a test event and returns the delivery result |

After creating a webhook, send a test and read the delivery's `responseStatus`. Subscribe only to the events the receiver uses. The signing secret follows the same rule as API keys: shown once, never repeated.

## Connectors that need the app

`get_connector_status` shows WhatsApp numbers, email mailboxes, the member's calendars, Meta Lead Ads (Pages, Conversions API, ad accounts) and websites: whether the plan includes them, what's connected and its health.

These can't be connected over MCP: a WhatsApp number needs a QR scan on the phone, calendars and Meta need a Google, Microsoft or Facebook sign-in, and mailboxes need their passwords typed in the app. Send the member the `page` link of that connector and tell them what to do there. For problems (a disconnected number, a mailbox with `status: "error"`, an expired Facebook sign-in), point them to the same page.

Websites are managed over MCP: see the enum-one-website-tracking skill.
