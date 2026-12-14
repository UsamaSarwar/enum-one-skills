---
name: enum-one-onboarding
description: Use when setting up a new ENUM One organization, copying one organization's setup to another, or reshaping an org's pipelines, fields, reasons, sources, tags, roles, option lists, automations, shared views and lifecycle rules in one go. Interview the owner, write a blueprint, show the plan, apply it. Load the enum-one skill first.
---

# Setting up an organization from a blueprint

A blueprint is an organization's setup as JSON: deal pipelines with their deal stages (kind, win probability, stalled days, lead status, icon, the fields asked for when a deal arrives, the default closed reason) and where the contact lifecycle stages start, closed lost / disqualification / won reasons, custom fields, lead sources, tags, roles, the option lists it changed (lead statuses, temperatures, capture methods, platforms, touchpoint types, deal contact roles, industries), automations (Create a Deal for New Contacts, Track Engagement), shared saved views and lifecycle rules. It holds no records and no secrets. Every tool takes `org` (the slug from `list_orgs`).

## Tools

| Tool | Use it to |
|---|---|
| `list_blueprints` | See ENUM One's starters (agency, B2B services, real estate, SaaS); with `key`, get one in full to adjust. |
| `export_org_config` | Get an organization's current setup as a blueprint, e.g. to copy it to another org or to edit it. |
| `plan_org_config` | Compare a blueprint with an org: what would be added or changed, what can't be done, what's kept. Changes nothing. |
| `apply_org_config` | Apply it. Without `confirm` it returns the plan; after the owner says yes, call again with `confirm: true` and the `confirm_token`. |
| `enum-one://org/config` | Read the setup before and after, section by section. |

Applying needs **settings.manage** (an owner or admin), and **roles.manage** for roles.

## Steps

1. **Read what exists.** `export_org_config` (or the `enum-one://org/config` resource). A new org already has ENUM One's default Sales pipeline, reasons, lead sources, and the Admin and Member roles.
2. **Interview the owner**, a few questions at a time:
   - What do you sell, and to whom? One sales process or several (new business, renewals, partners)?
   - What happens between first contact and a signed deal? Name each step and roughly how likely a deal at that step is to close.
   - When is a lead "marketing qualified", "sales qualified", and a customer?
   - Why do you lose deals? When do you turn a lead away?
   - What do you need to know about each deal, contact and company that isn't a standard field? (Check `describe_record_fields` first: ENUM One already has many.)
   - Where do leads come from beyond the usual channels? Which tags do you use today?
   - Who works in the CRM, and what should each kind of person see and change?
3. **Start from the closest starter** (`list_blueprints` with its key) or the org's own export, and change it to fit the answers. Keep names in the owner's words.
4. **Plan.** `plan_org_config` and show the owner the changes in plain words, plus anything under `cantApply` and `keptAsIs`.
5. **Apply** after a clear yes: `apply_org_config` with `confirm: true` and the token. It runs in rounds: a new pipeline gets its stages, order and lifecycle starts after it's created.
6. **Check.** `plan_org_config` again must say `upToDate: true`. Read `enum-one://org/config` and tell the owner what's set up and what's next (connect the website, WhatsApp or email, invite the team, import data with the data migration skill).

## Rules the blueprint follows

- Things are matched by name, case ignored. A pipeline, stage, field, reason, source, tag or role with the same name is changed, never duplicated.
- A blueprint never deletes anything it doesn't list (it reports it under `keptAsIs`). The only removals are the default stages of a pipeline the apply just created.
- Each pipeline has one won stage, and at least one lost and one disqualified stage. Open stages need a win probability.
- A field's type and a stage's kind never change; the plan reports a clash instead.
- Lifecycle starts are stage names and go in order: Marketing Qualified, then Sales Qualified, then Customer.
- The Owner role is never changed. Permissions not named for a role stay as they are.
- Custom fields are named `custom.{{Label}}` (in stage prompts and views), and a shared view's pipeline, stages, tags, reasons and sources are `{{pipeline:Name}}`, `{{stage:Pipeline::Stage}}`, `{{tag:Name}}`, `{{reason:kind::Name}}`, `{{source:Name}}`, so they find the same things in another org. Keep these forms when you edit a blueprint.
- Option list entries: ENUM One's carry their `key` (never change it); the org's own have only a label. A list in the blueprint is the whole list, in order; lists left out stay as they are.
- What names something an earlier step creates (a view on a new pipeline, a prompt on a new field) waits for a later round (`inALaterRound` in the plan); apply runs the rounds itself.
- Shared views that filter on a person or a record can't be copied; `export_org_config` lists them under `notExported`. Personal views never travel.

## Pitfalls

- Applying to the wrong org. Repeat the org's name in the plan you show, and use the slug the owner chose.
- Too many stages. Five to seven open stages is plenty; each should be a step a deal really goes through.
- Fields that ENUM One already has (Deal Type, Service / Product Interest, Lead Status, Temperature). Check before adding a custom one.

## Example tasks

- "Set up our CRM, we're a real estate brokerage." → interview, `list_blueprints` key `real-estate`, adjust, plan, apply, check.
- "Copy our setup from the Dubai org to the new Riyadh org." → `export_org_config` in the first, `plan_org_config` then `apply_org_config` in the second.
- "Add a Renewals pipeline with Due, Contacted, Renewed and Churned." → export, add the pipeline (Renewed won, Churned lost, plus a disqualified stage), plan, apply.
- "Did anyone change our pipeline since we set it up?" → `plan_org_config` with the saved blueprint; report what differs.
