---
name: enum-one-pipeline-design
description: Use when a member of an ENUM One organization wants to design, set up or change a deal pipeline from how they sell, e.g. "set up our sales pipeline", "add a Demo stage", "our deals go lead → call → proposal → contract". Turns a described sales process into deal stages with win probabilities, closed reasons and lifecycle starts, shows the plan, then applies it with the pipeline tools. Load the enum-one skill first.
---

# Design a deal pipeline

A **deal pipeline** is the path a deal takes from first contact to closed. Its **deal stages** are the board columns. Each open stage has a **win probability** (0–100%), which gives the **weighted amount** (amount × probability) in forecasts. Every pipeline also has closed stages: one **Closed won** stage and at least one **Closed lost** and one **Disqualified** stage.

Changing pipelines needs a role that manages settings. Check `canManage` in `get_pipelines` (or `list_orgs`) before you plan changes, and tell the member early if they can't.

## 1. Read what is there

Call `get_pipelines` and `list_deal_reasons`. Note:
- the pipelines, which one is the default, and how many deals each stage holds;
- each pipeline's `lifecycleStarts` (where contacts become Marketing Qualified, Sales Qualified and Customer);
- `choices.leadStatuses` and `choices.promptFields`, the values stages may use.

If the member wants a change to an existing pipeline, work on it. Create a new pipeline only when they sell in a clearly different way (another product line, partners, renewals).

## 2. Turn their process into stages

Ask what you need, briefly: the steps a deal goes through, what must be true to move on, and how often deals at each step end up won. Then draft:

| Stage | Kind | Win probability | Notes |
|---|---|---|---|
| One row per step | open | rising with each step | lead status it sets, stalled after N days, fields to fill |
| Won | won | 100 | |
| Lost | lost | 0 | default reason, if any |
| Disqualified | disqualified | 0 | |

Guidelines:
- **5 to 8 open stages.** Each one is a step the deal *reaches* (Discovery Call Done, Proposal Sent), not an activity.
- **Probabilities rise** from stage to stage. Use the member's own numbers when they have them. Otherwise suggest, for example, 10, 20, 40, 60, 80, and say they are a starting point.
- **Holding stages** (On Hold, Unknown, Partnerships) are open stages off the lifecycle ladder: `on_lifecycle_ladder: false`.
- **Icon:** every stage shows its number in the pipeline (1, 2, 3…) until it gets an icon, on the board, the sidebar and the Inbox. Offer icons only when the member asks; `update_stage` with `icon` (null goes back to the number).
- **Stalled after:** days a deal may sit in a stage before it shows as stalled. Suggest it only for stages where speed matters.
- **Extra closed stages** (Junk Lead next to Lost) are `lost` or `disqualified` stages. Give one a `default_reason_id` so moving a deal there doesn't ask for a reason.
- **Lifecycle starts:** where a contact becomes Marketing Qualified (`mql`), Sales Qualified (`sql`) and Customer (`customer`). Customer usually starts at the won stage, Sales Qualified at the first stage after qualification. Starts must run in order.
- **Stage prompts:** deal fields asked for when a deal arrives (amount and close date at Proposal; won reason at Won). Keep them short; the member can skip them. `set_stage_prompts` with `reset: true` restores ENUM One's defaults.
- **Reasons:** suggest closed lost reasons (Price, Timing, Went with a competitor, No response) and disqualification reasons (Not a fit, Spam, No budget) only where the lists are empty or the member asks.

## 3. Show the plan, then apply it

Show the table and list every change: stages added, renamed, reordered or deleted, and where their deals go. Get a clear yes. Then apply in this order:

1. `create_pipeline` (new pipeline only). It starts with ENUM One's default stages; rename, change or delete them instead of adding everything again.
2. `update_stage` for names, probabilities, lead statuses, stalled days, holding stages, default reasons and icons.
3. `add_stage` for new stages (`kind` open, lost or disqualified; open stages need `probability`).
4. `reorder_stages` with **every** stage id of the pipeline, in order.
5. `delete_stage` for stages that go. A stage with deals needs `move_deals_to`. Show the preview to the member, then call again with `confirm: true`.
6. `set_lifecycle_start` for mql, sql and customer.
7. `set_stage_prompts` where asked.
8. `add_deal_reason` / `rename_deal_reason` / `archive_deal_reason` for the reason lists.
9. `update_pipeline` with `make_default: true` if this pipeline should be the default.

Every tool returns the pipeline as it is after the change. Use the returned ids for the next call, and finish by summarizing the final pipeline from the last result.

## Lifecycle rules

`get_lifecycle_rules` / `set_lifecycle_rules` set org-wide rules: what makes a lead Marketing Qualified (converted website visit, form submission, reply after outreach, meeting booked), what a Former Customer becomes with a new deal, and whether contacts whose deals all closed lost become Lost Lead. Saving them recomputes every contact's lifecycle stage, so change them only when the member asks.

## Don't

- Don't delete stages or pipelines that hold deals without telling the member where the deals go.
- Don't add a second won stage: a pipeline has exactly one.
- Don't invent lead statuses or prompt fields: use only the keys in `get_pipelines` `choices`.
