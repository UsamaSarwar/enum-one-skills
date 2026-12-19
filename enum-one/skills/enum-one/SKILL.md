---
name: enum-one
description: Use when working in ENUM One (the Customer & Revenue Operating System by Enum Digital) through its MCP server, to set up, configure or update an organization, or to read its CRM. Explains how ENUM One is organized, the terms it uses, how to pick the organization, and the rules every change follows. Load it before any other enum-one-* skill.
---

# ENUM One

ENUM One is a SaaS for B2B revenue teams. It is made of suites:

| Suite | What it covers |
|---|---|
| CRM | Contacts, companies, deals, deal pipelines, tasks, notes, saved views |
| Visitor | Website tracking, visitors and their journeys |
| Inbox | WhatsApp and email conversations, notifications |
| Insights | Reports and the home dashboard |
| Connect | Connectors, REST API, webhooks, import and export, calendar sync, this MCP server |
| Campaigns | Campaign attribution |

The MCP server is at `https://one.enumdigital.com/api/mcp`. The member signs in with OAuth, and you act **as that member**, with their role in each organization.

## Start here

1. Call `whoami` to see who you act as.
2. Call `list_orgs`. Each organization shows the member's role, `canManage` (the settings areas their role can change) and `mcpEnabled`.
3. Pass the org's `slug` as `org` to every other tool. You may leave it out only when the member has exactly one organization.

If `mcpEnabled` is false, the organization's plan doesn't include the MCP server. Say so and stop, except for billing: an owner can still call `get_billing`, `get_checkout_link` and `get_billing_portal_link` to upgrade (skill `enum-one-billing`).

Other things every member can do:
- `list_notifications` shows the member's notifications (the bell) and `mark_notifications_read` marks them read.
- `get_home_summary` gives the Home dashboard's numbers.
- `create_organization` makes a new organization with the member as owner (`name`, `slug`; up to 10 per person). Use the returned `org` from then on. To set it up in one go, follow the `enum-one-onboarding` skill (blueprints).
- `accept_invitation` joins an organization from an invite link sent to the member (preview first).
- The member's own account: `get_my_account`, `change_my_email`, `change_my_password`, `set_my_photo`, `sign_out_devices`, MCP keys and AI apps (skill `enum-one-configuration`).
- Moving data in from another CRM or a spreadsheet, or exporting a list: the `enum-one-data-migration` skill.

Everything a member can do in ENUM One works here, connecting WhatsApp numbers and mailboxes, sending chat messages and files included. Sign-ins at Google, Microsoft and Facebook are links the member opens (`get_connect_link`).

## Rules for every change

- **Read before you write.** Look at the current setup first, and change only what the member asked for.
- **Say what you will change, then change it.** For anything that deletes, removes, archives or sends, show the member the preview and get a clear yes first.
- **Confirm with the preview's token.** Tools that take `confirm` answer first with a `preview` and a `confirm_token`. After the member agrees, call the same tool again with exactly the same inputs, `confirm: true` and that `confirm_token`. Tokens last 5 minutes and fit only those inputs: if you change an input, preview again. Without a valid token nothing changes.
- **Undo.** Changes you make to contacts, companies and deals show in their history as "via <app>". `list_my_ai_changes` lists the member's own from the last 30 minutes, and `undo_ai_change` puts one back (old values, a new record to the trash, a deleted one restored), newest first.
- **The role decides.** If a tool answers that the role doesn't allow something, tell the member to ask an admin of the organization. Don't retry, and don't look for another way round.
- **Plan limits** (seats, records, mailboxes and so on) come back as a plain message. Pass it on as it is.
- **Errors with a support reference** are ENUM One's side. Give the member the reference, and don't retry more than once.
- Statements to the member must be true: say only what the tools returned.

## Terms

ENUM One uses HubSpot's pipeline terms. Use these words with the member:

| Use | Not |
|---|---|
| Deal | Opportunity |
| Deal pipeline (an org can have several) | Funnel, sales process |
| Deal stage, with a win probability % | Status, step |
| Closed won, closed lost, disqualified | Won/lost status, archived |
| Closed lost reason, disqualification reason | Loss note |
| Amount, close date, weighted amount (amount × probability) | Value, expected date |
| Deal owner | Assignee |
| Board view, table view | Kanban, grid |

The contact lifecycle runs Lead → Marketing Qualified → Sales Qualified → Customer, plus Lost Lead and Former Customer. ENUM One sets it from deals and visits; members don't type it.

## Organization basics

- **Dates and times** are in the organization's timezone. Amounts are in its currency unless a deal has its own.
- **Records:** contacts, companies, deals and activities each have an owner. Roles see all records or only their own.
- **Deleting a record** moves it to the trash, where it can be restored.
- **Original Source** is written once, when a contact or deal is created.
