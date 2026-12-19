---
name: enum-one-billing
description: Use when an owner of an ENUM One organization asks about its plan, trial, seats, price, invoices or receipts, or wants to upgrade to Pro, apply a promo code, change the card, switch monthly or yearly, or cancel, through the ENUM One MCP server. Load the enum-one skill first.
---

# ENUM One: plans and billing

ENUM One has two plans:

| Plan | Price | What it includes |
|---|---|---|
| **Free** | $0 | One member, up to 1,000 records, the CRM. No connectors, reports, CSV import, API, webhooks or MCP server. |
| **Pro** | $99 per seat a month, or $1,188 per seat a year | Everything, for the whole team. Seats follow the organization's active members, prorated. |

A new Pro subscription starts with a **7-day free trial** (card required; nothing is charged if it's cancelled during the trial), once per organization and per owner.

**Only owners** can see or change billing. For anyone else the tools answer that they should ask an owner; pass that on.

These three tools work on every plan, including Free, so an owner can upgrade from here even though the rest of the MCP server is off on Free.

## Tools

| Tool | What it does |
|---|---|
| `get_billing` | Plan and status (Free, trial, paying, payment due, canceling, comped), seats billed, price, trial end or renewal, discount, account credit, the last 12 invoices with PDF links |
| `get_checkout_link` | A Stripe Checkout link to start Pro, `period` monthly or yearly, optional `promo_code`. Includes the trial when the organization can have one |
| `get_billing_portal_link` | A Stripe link (optionally straight into one task) to change the card, switch monthly or yearly, download receipts, or cancel at the end of the period |

## How to help

- **"What plan are we on?" / "When is the next charge?"** Call `get_billing` and answer from it: plan, status, seats × price, and `trialEndsAt` or `renewsAt`.
- **Upgrading.** Ask monthly or yearly (yearly is $1,188 per seat, the same as 12 months), and whether they have a promo code. Call `get_checkout_link` and give them the link to open in their browser. Say whether the trial applies (`trialAvailable` in `get_billing`). You never take card details; Stripe does.
- **Promo codes.** Pass the code as `promo_code`. If it isn't valid for this organization (expired, used up, for someone else, or only for the other billing period), the answer says why. Tell them, and offer the link without it.
- **Change the card, switch period, cancel, receipts.** Call `get_billing_portal_link` (with `task` `update_card`, `switch_period` or `cancel` to open straight into that step) and give them the link. Cancelling keeps Pro until the end of the period they paid for, then the organization moves to Free; their data stays.
- **Payment due.** `status` says payment due and `keepsProUntil` (or 7 days after `paymentDueSince`) is the date Pro ends unless they update the card. Give them the portal link.
- **Comped.** "Pro at no charge" has nothing to pay. If `comp.endsAt` is set, they can subscribe before that date with `get_checkout_link` (no trial).

Links expire: a Checkout link after 24 hours, a portal link within minutes. Ask for a new one rather than reusing an old link.

Refunds, credits, custom prices and trial extensions are made by ENUM One's team, not over MCP. Point the owner to ENUM One support for those.

- **What's the next bill?** `get_billing` → `subscription.nextInvoice` is the amount after any coupon or account credit (`listPrice` is before); `firstFullCharge` says when the full price starts. Don't quote price × seats while a discount is running.
