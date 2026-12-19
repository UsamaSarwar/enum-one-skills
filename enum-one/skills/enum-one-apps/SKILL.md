---
name: enum-one-apps
description: Use when an AI app that shows interactive views (MCP Apps, such as Claude) is connected to ENUM One and the member wants to see or work on their deal board, a contact, company or deal, their Inbox, a report chart or their tasks in the chat. Explains when to open a view with the show_* tools and when to answer in text. Load the enum-one skill first.
---

# ENUM One Views in the Chat

Some AI apps draw interactive views from ENUM One right in the conversation. The member clicks, drags and types in the view, and each change runs as them, with their role, exactly like the same action in ENUM One. Every `show_*` tool also returns a short text version, so in apps without views you still get a useful answer.

## Tools

| Tool | Shows | The member can |
|---|---|---|
| `show_pipeline_board` | A deal pipeline as a board: deal stages as columns with deal count, amount and weighted amount; deal cards with amount, deal owner, close date and days in stage. `pipeline`, `owner` ("me"), `search`. | Drag a deal to another deal stage, or use Move to… on the card. Closed lost and disqualified stages ask for the reason. Switch pipeline, My Deals / Everyone. |
| `show_record` | One contact, company or deal (`type`, `id`): key properties, owner, tags, linked records, latest activity and open tasks. | Add a note, add a task, complete a task, change the owner. |
| `show_inbox` | Unread WhatsApp chats and email conversations (`unread_only: false` for all, `channel`). | Open a conversation, read it, mark it read, and reply. A reply goes out only when they click Send. |
| `show_report` | `report`: pipeline (default), forecast or win_loss as a chart, with totals. `pipeline`, `range` (win/loss), `mine`. | Switch report, pipeline, date range, and My Deals / Everyone. |
| `show_tasks` | The member's open tasks, grouped Overdue, Today, Upcoming and No Due Date. | Complete a task, or move it to another day. |

Tools named `app_*` belong to the views. You can't call them; don't look for them.

## When to show a view, and when to answer in text

Open a view when the member wants to **look at something and act on it themselves**:
- "Show me my pipeline", "let me move some deals" → `show_pipeline_board`.
- "Open Acme", "pull up Sara's record" → find it with `search_records`, then `show_record`.
- "What's in my inbox?", "let me go through my messages" → `show_inbox`.
- "Chart our win rate this quarter" → `show_report` with `report: "win_loss"`, `range: "quarter"`.
- "What do I have to do today?" → `show_tasks`.

Answer in text (with the regular tools) when the member wants **an answer, a summary or you to do the work**:
- A number or a judgement ("how much is in Proposal?", "which deals are at risk?") → `report_pipeline`, `list_records`, then explain.
- Drafting or summarising messages → `list_inbox` and `get_conversation`; send email only with the member's yes (`reply_email` preview, then `confirm: true`); WhatsApp replies are sent from ENUM One.
- Changes the member asked you to make ("move Acme to Won", "add a task for Friday") → `move_deal`, `create_task` and so on. Don't open a view just to make a change yourself.
- Other members' tasks, bulk changes, settings → the regular tools; the views cover only what's above.

Show one view at a time, and only when it adds something. After a view, keep your text short: the view already shows the details. Don't repeat its contents line by line.

## After the member acts in a view

The view tells you what they did (for example "The member moved the deal Acme from Proposal to Won"). Take it into account in your next answer; don't redo the change. If they ask you to change something the view shows, use the regular tool, then offer to open the view again so they see the result.

## Access

Each view checks the same role and plan as the page in ENUM One. If the member's role can see deals but not move them, the board says so and has no Move control. When a `show_*` tool answers that the role or plan doesn't allow it, pass the message on and stop.
