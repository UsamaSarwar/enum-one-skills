---
name: enum-one-inbox
description: Use when reading or answering WhatsApp chats and email conversations in ENUM One's Inbox through its MCP server, emailing a contact from a connected mailbox, sending chat messages and files, triaging unread conversations, tagging them, or linking them to contacts. Load the enum-one skill first, and enum-one-crm to find contacts.
---

# ENUM One Inbox

The Inbox merges WhatsApp chats and email conversations, newest first. Messenger and Instagram chats of the org's Facebook Pages share the WhatsApp side: they come under channel `whatsapp`, need the same plan flag and permissions, and carry `app` (`messenger` or `instagram`); Meta shares no phone or email for them, so they're linked to contacts by hand. Replies go out from the same WhatsApp number, Page, Instagram account or mailbox the conversation came in on. You act as the member: the plan must include the channel (WhatsApp Inbox, Email Mailboxes) and their role must allow it (`whatsapp.view`/`whatsapp.reply`, `email.view`/`email.reply`). Every tool takes `org`.

## Tools

| Tool | Use it to |
|---|---|
| `list_inbox_accounts` | See the WhatsApp numbers and mailboxes the member can read, which can send now, the mailboxes they may email contacts from (`sendFrom`), and the org's tags. |
| `list_inbox` | List conversations: `channel`, `unread_only`, `unlinked_only`, `accounts`, `tags`, `lifecycle_stages` (the linked contact's lifecycle stage), `deal_stage_ids` (the contact has a deal in that stage; ids from `get_pipelines`), `search`, `limit`. Each has a `key` ("whatsapp:<id>" or "email:<id>"), the person, linked contact, current deal, last message, unread count and tags. |
| `get_inbox_counts` | The Inbox left pane's counts: Inbox, unread, not a contact yet, archived; unread per channel; conversations per lifecycle stage, per deal stage (by pipeline) and per tag. |
| `get_conversation` | Read a conversation's messages (oldest first; `next` → `before` for earlier ones), the linked contact with owner, company and current deal, and whether the member can reply. |
| `reply_email` | Reply (or `reply_all`) in an email conversation, with `attachments` (link or base64). Preview first, then `confirm: true`. |
| `send_chat_message` | Send text and/or a file (link or base64, up to 16 MB) in a WhatsApp, Messenger or Instagram chat. Preview first, then `confirm: true`. |
| `start_chat` | Open a WhatsApp chat with a contact or a number on one of the org's numbers (sends nothing). |
| `retry_message` | Send a failed chat message or email again (preview first). |
| `get_attachment_link` | A 5-minute download link to a chat message's file or an email attachment. |
| `send_email` | Email people about a contact, company or deal from a mailbox, optionally from a template, with `attachments`. Preview first, then `confirm: true`. |
| `mark_read` / `mark_unread` | Change read state of one or many conversations. |
| `forward_email` | Forward an email of a conversation (with its files) to other addresses from the same mailbox. Preview first, `confirm: true` to send. |
| `archive_conversations` / `restore_conversations` | Move conversations to the Archived list and back. Archive previews first (`confirm: true` to apply); nothing is deleted. |
| `set_conversation_tags` | Add or remove the org's tags on conversations. A conversation linked to a contact shares the contact's tags: tagging it tags the contact and the contact's other conversations, and a contact's tags (`set_record_tags` and the like) show on its conversations. On a WhatsApp number that syncs lists with tags, the change reaches the phone's list at the number's next sync (`sync_whatsapp_number` with `lists`). |
| `link_conversation` | Link a conversation to a contact, unlink it, or add the person as a new contact. |

To connect a number or mailbox, see enum-one-configuration (`connect_whatsapp_number`, `connect_mailbox`).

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
- **Chat replies and emails are both sent here.** `send_chat_message` answers WhatsApp, Messenger and Instagram chats from their number or Page; `reply_email`, `forward_email` and `send_email` send email. All preview first.
- **Reading never marks anything read** and never tells WhatsApp the messages were seen.
- **`mark_read`** sends no WhatsApp read receipts. For email it also marks the mail read (or `mark_unread` unread) in the mailbox when the mailbox's Sync Read Status is on (the default; `update_mailbox` `syncReadState`).
- **Archive** hides a conversation from the Inbox; a new incoming message brings it back by itself. List archived ones with `list_inbox` and `archived_only: true`; the email Sent folder is `sent_only: true`, and holds email sent from ENUM One and from the member's other email apps (the mailbox's Sent folder is synced too). Archiving WhatsApp chats needs the WhatsApp reply permission. Starting a new WhatsApp chat is done in the app (Inbox → New Chat), since it sends through the linked phone.
- **Paused or disconnected numbers** and turned-off mailboxes can't send. Say so and give the Connectors page; don't retry.
- **Personal mailboxes** reply only for their owner. Teammates see "only they can reply from it".
- Email bodies are plain text with `**bold**`, `*italic*`, `[links](https://…)` and `- ` lists. Merge fields look like `{{contact.first_name}}`.
- Links in sent messages may be tracked when the organization tracks engagement.
- Times are in the organization's timezone.

## Example requests

- "What's waiting for me in the Inbox?" → `list_inbox` `unread_only: true`, then a short summary per conversation.
- "Reply to Sara on WhatsApp that the quote is coming tomorrow." → `list_inbox` `search: "Sara"`, `get_conversation`, `send_chat_message` without `confirm` to show the preview, then with `confirm: true` once the member agrees.
- "Email Omar the follow-up template." → `search_records`, `send_email` with `template: "Follow-up"` preview, then confirm.
- "Tag all unread chats from the Dubai number as Hot." → `list_inbox_accounts`, `list_inbox` with `accounts` and `unread_only`, `set_conversation_tags` `add: ["Hot"]`.
