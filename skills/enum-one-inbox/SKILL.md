---
name: enum-one-inbox
description: Use when reading or answering WhatsApp chats and email conversations in ENUM One's Inbox through its MCP server, emailing a contact from a connected mailbox, triaging unread conversations, tagging them, or linking them to contacts. Load the enum-one skill first, and enum-one-crm to find contacts.
---

# ENUM One Inbox

The Inbox merges WhatsApp chats and email conversations, newest first. Replies go out from the same WhatsApp number or mailbox the conversation came in on. You act as the member: the plan must include the channel (WhatsApp Inbox, Email Mailboxes) and their role must allow it (`whatsapp.view`/`whatsapp.reply`, `email.view`/`email.reply`). Every tool takes `org`.

## Tools

| Tool | Use it to |
|---|---|
| `list_inbox_accounts` | See the WhatsApp numbers and mailboxes the member can read, which can send now, the mailboxes they may email contacts from (`sendFrom`), and the org's tags. |
| `list_inbox` | List conversations: `channel`, `unread_only`, `unlinked_only`, `accounts`, `tags`, `lifecycle_stages` (the linked contact's lifecycle stage), `deal_stage_ids` (the contact has a deal in that stage; ids from `get_pipelines`), `search`, `limit`. Each has a `key` ("whatsapp:<id>" or "email:<id>"), the person, linked contact, current deal, last message, unread count and tags. |
| `get_inbox_counts` | The Inbox left pane's counts: Inbox, unread, not a contact yet, archived; unread per channel; conversations per lifecycle stage, per deal stage (by pipeline) and per tag. |
| `get_conversation` | Read a conversation's messages (oldest first; `next` → `before` for earlier ones), the linked contact with owner, company and current deal, and whether the member can reply. |
| `reply_email` | Reply (or `reply_all`) in an email conversation. Preview first, then `confirm: true`. |
| `send_email` | Email people about a contact, company or deal from a mailbox, optionally from a template. Preview first, then `confirm: true`. |
| `mark_read` / `mark_unread` | Change read state of one or many conversations. |
| `forward_email` | Forward an email of a conversation (with its files) to other addresses from the same mailbox. Preview first, `confirm: true` to send. |
| `archive_conversations` / `restore_conversations` | Move conversations to the Archived list and back. Archive previews first (`confirm: true` to apply); nothing is deleted. |
| `set_conversation_tags` | Add or remove the org's tags on conversations. |
| `link_conversation` | Link a conversation to a contact, unlink it, or add the person as a new contact. |

Connecting a number or mailbox needs a person in the app: `get_connector_status` gives the link.

## Workflows

**Triage unread**
1. `list_inbox` with `unread_only: true`.
2. For each, give the member one line: who, channel, what they want (from `lastMessage`), and their deal stage if any. `get_conversation` the ones that need more context.
3. Offer replies, tags or links. Mark conversations read with `mark_read` only when the member says so.

**Conversations by lifecycle or deal stage**
1. `get_inbox_counts` to see which lifecycle stages and deal stages have conversations.
2. `list_inbox` with `lifecycle_stages: ["sql"]` or `deal_stage_ids: [<stage id>]` (add `unread_only` to triage just those).

**Summarize a chat**
`get_conversation` with the key. Summarize what the person asked, what we promised, open questions, and the contact's deal (stage, amount, owner). Page back with `before` only if the start of the conversation matters.

**Draft and send an email reply**
1. `get_conversation` to read the thread and check `canReply` (`replyBlocked` says why not).
2. Draft the text with the member.
3. Call `reply_email` **without** `confirm`. Show the member the preview exactly: to, from, subject, text.
4. Only after a clear yes, call again with the same inputs and `confirm: true`. Then report the status from the answer.

**Email a contact**
1. `search_records` for the contact (enum-one-crm). `list_inbox_accounts` if you need the mailbox, `list_email_templates` for templates.
2. `send_email` with `record`, `subject` and `body` (or `template`), without `confirm`. Show the preview, including any `emptyMergeFields`.
3. Send with `confirm: true` after a clear yes. The email is logged on the record's timeline and starts an Inbox conversation.

**Link to a contact**
For an unlinked conversation (`contact: null`), `search_records` by name, phone or email. If one contact matches, `link_conversation` with `contact_id`. If none does and the member agrees, `link_conversation` with `create_contact: true`.

## Rules and gotchas

- **Sending can't be undone.** Never call a send tool with `confirm: true` before the member has seen that preview and said yes. Don't change the text between the preview and the send.
- **WhatsApp replies are sent from ENUM One, not over chat.** Read, summarize and draft WhatsApp messages here, then give the member the chat's `url` to send it. Email replies and emails to contacts are sent here.
- **Reading never marks anything read** and never tells WhatsApp the messages were seen.
- **`mark_read`** changes read state in ENUM One only. It sends no WhatsApp read receipts.
- **Archive** hides a conversation from the Inbox; a new incoming message brings it back by itself. List archived ones with `list_inbox` and `archived_only: true`; the email Sent folder is `sent_only: true`. Archiving WhatsApp chats needs the WhatsApp reply permission. Starting a new WhatsApp chat is done in the app (Inbox → New Chat), since it sends through the linked phone.
- **Paused or disconnected numbers** and turned-off mailboxes can't send. Say so and give the Connectors page; don't retry.
- **Personal mailboxes** reply only for their owner. Teammates see "only they can reply from it".
- Email bodies are plain text with `**bold**`, `*italic*`, `[links](https://…)` and `- ` lists. Merge fields look like `{{contact.first_name}}`.
- Links in sent messages may be tracked when the organization tracks engagement.
- Times are in the organization's timezone.

## Example requests

- "What's waiting for me in the Inbox?" → `list_inbox` `unread_only: true`, then a short summary per conversation.
- "Draft a WhatsApp reply to Sara that the quote is coming tomorrow." → `list_inbox` `search: "Sara"`, `get_conversation`, write the draft, and give the chat's link so the member sends it from ENUM One.
- "Email Omar the follow-up template." → `search_records`, `send_email` with `template: "Follow-up"` preview, then confirm.
- "Tag all unread chats from the Dubai number as Hot." → `list_inbox_accounts`, `list_inbox` with `accounts` and `unread_only`, `set_conversation_tags` `add: ["Hot"]`.
