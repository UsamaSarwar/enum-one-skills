---
name: enum-one-activities
description: Use when reading a record's timeline or adding notes, tasks, calls, meetings and touchpoints in ENUM One through its MCP server, or when managing a member's tasks (complete, reschedule, reassign). Load the enum-one and enum-one-crm skills first.
---

# ENUM One activities

Activities are notes, tasks, calls, meetings and emails, linked to contacts, companies and deals. Each record's timeline also shows its history (who changed what). You act as the member: they edit their own activities, and roles that edit all records can edit any. Every tool takes `org`.

## Tools

| Tool | Use it to |
|---|---|
| `list_activities` | Read a record's timeline, newest first, 20 at a time (`next` → `before` for older). `kind` narrows it: note, task, call, meeting, email, or changes. |
| `list_tasks` | A member's tasks (`me` by default, a name, or `everyone`), open or completed (last 30 days), by due: overdue, today, next_7_days, no_date. |
| `create_note` | Add a note to one or more records. |
| `create_task` | Create a task with a due time, assignee, priority, reminder and linked records. |
| `log_call` / `log_meeting` | Log a call or meeting with when, how long, outcome and notes. |
| `complete_task` | Mark a task done, or reopen it with `done: false`. |
| `reschedule_tasks` | Move tasks to another day, keeping their time. |
| `update_activity` | Change a note, task, call or meeting. Only the fields you pass change. |
| `delete_activity` | Delete an activity for good (preview first). |
| `log_touchpoint` | Log an enquiry or interaction that happened outside ENUM One on a contact. |

Find record ids with `search_records` (enum-one-crm). Records are passed as `{"type": "contact", "id": "…"}`.

## Workflows

**After a sales call**
1. `search_records` for the contact; `get_record` it to see their open deal.
2. `log_call` with `records` [contact, deal], `outcome` (connected, left_voicemail, no_answer, busy, wrong_number), `duration_minutes` and the notes in `body`.
3. `create_task` for the follow-up ("Send revised quote", `due` "2027-01-05 10:00", linked to the deal).
4. Update the deal with enum-one-crm if something changed (amount, next step, deal stage).

**Brief me on an account**
`get_record` the company or deal, then `list_activities` on it. Summarize the latest notes, calls, open tasks and recent changes, with links.

**Plan my day**
`list_tasks` with `due: "overdue"`, then `due: "today"`. Offer to `reschedule_tasks` or `complete_task`.

**Log a walk-in enquiry**
`log_touchpoint` on the contact with `type` (the org's touchpoint type, like "Walk In"), optional `source`, `campaign` and `note`. An Acquisition type counts as an enquiry: it joins the contact's open deal, or gives the next deal its attribution, and moves their Latest Source. If the type is wrong, the answer lists the org's types.

## Rules and gotchas

- **Times are in the organization's timezone.** Write `YYYY-MM-DD HH:mm`; a date alone means 09:00. Answers show local times and the `timezone`.
- **Notes** are plain text with `**bold**`, `*italic*`, `- ` list lines and links. Mention a member with `@[Name](member id)` (ids from `describe_record_fields` → owner options); they get notified.
- **Tasks** are assigned to the member by default. A reminder needs a due time. The assignee is notified.
- **Call outcomes** change the number called: connected marks it valid, wrong_number marks it wrong. Ask before logging a wrong number.
- **Emails** show in timelines but can't be created, edited or deleted here.
- **Deleting** an activity can't be undone: call `delete_activity` without `confirm`, show the preview, and confirm only after a clear yes.
- **Comments** in the app are the record's notes (the Comments panel lists notes and adds new ones, like Attio's comments). Use `create_note` and `list_activities` for them.
- Touchpoints can't be deleted. Log one only when the member says it happened.

## Example requests

- "Log that I called Sara, she wants a proposal by Friday." → `log_call` (outcome connected) + `create_task` "Send proposal", due Friday 09:00, linked to her deal.
- "What happened with the Al Waha deal last week?" → `search_records`, `list_activities` on the deal.
- "Push all my overdue tasks to Monday." → `list_tasks` `due: "overdue"`, `reschedule_tasks` with their ids and Monday's date.
- "Add a note on Omar's contact: met at GITEX, interested in WhatsApp automation." → `create_note`.
