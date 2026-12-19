---
name: enum-one-calendar
description: Use when reading the team's calendars in ENUM One through its MCP server - who is free or busy, a member's meetings, which calendars sync and who they're shared with. Load the enum-one skill first.
---

# ENUM One team calendars

Members connect their Google or Outlook calendars by signing in there: `get_connect_link` (google_calendar or outlook_calendar) gives the link to open. Meetings with contacts land on the contacts' timelines by themselves. The plan must include calendar sync.

## Tools

| Tool | Use it to |
|---|---|
| `list_calendars` | The member's connected accounts and calendars (syncing or not, shared with whom), and whose calendars they can see. Owners also see teammates' accounts, read only. |
| `list_calendar_events` | Events between two days (at most 62), optionally only some people (`people`: `me`, names, emails) or matching `search` (title, place, organizer, guests or calendar name). |
| `set_calendar_sync` | Turn one of the member's own calendars on (syncs now) or off (its events leave the Calendar). |
| `share_calendar` | Set which teammates see one of the member's own calendars (replaces the list). |
| `sync_calendar` | Sync one of the member's connected accounts now. |

## Rules

- Who sees whose calendars follows the role's Team Calendars setting and the shares members set. Teammates' private events come back as **Busy** with no details; never guess what they are.
- Days and times are in the organization's timezone; all-day events have dates only.
- Members change only their own calendars.

## Example requests

- "Is Omar free Thursday afternoon?" → `list_calendar_events` with that day and `people: ["Omar"]`.
- "What meetings do I have this week?" → `list_calendar_events` from Monday to Sunday (the Calendar page's week) with `people: ["me"]`.
- "When is my next call with Noura?" → `list_calendar_events` over the coming weeks with `search: "Noura"`.
- "Share my work calendar with Priya." → `list_calendars`, then `share_calendar` with the calendar's id and everyone it's shared with now plus Priya.
