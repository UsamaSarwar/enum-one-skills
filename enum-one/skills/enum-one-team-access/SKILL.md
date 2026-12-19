---
name: enum-one-team-access
description: Use when managing who has access to an ENUM One organization through its MCP server - listing members, inviting people, changing roles, turning access off, removing members, or creating and editing roles and their permissions. Load the enum-one skill first.
---

# ENUM One: team, roles and permissions

Every member of an organization has one **role**. A role is a set of permissions; the **Owner** role has every permission and can't be changed or deleted. ENUM One checks every change against the member's own role, so the tools only do what the member could do in Settings → Members and Settings → Roles.

| Area | Needs |
|---|---|
| Read members and roles | Any member |
| Invitations, roles of members, access on/off, removing | `members.manage` (Manage Members) |
| Creating, editing and deleting roles | `roles.manage` (Manage Roles) |
| Granting or removing the Owner role, changing an owner | An owner |

`list_orgs` shows in `canManage` whether the member has these.

## Tools

| Tool | What it does |
|---|---|
| `list_members` | Members with user id, email, role and status (active or deactivated); search by name or email with `query`, narrow by `status` or `role` |
| `list_invitations` | Open invitations with id, email, role and expiry |
| `invite_member` | Invites an email with a role (default Member); returns the invite link |
| `resend_invitation` | New link and 7-day expiry; the old link stops working |
| `revoke_invitation` | Cancels an open invitation (preview, then `confirm: true`) |
| `change_member_role` | Gives a member another role |
| `deactivate_member` / `reactivate_member` | Turns access off or back on; records and role stay |
| `remove_member` | Removes a member (preview, then `confirm: true`) |
| `list_roles` | Roles with their permission matrix and member counts |
| `describe_permissions` | Every object, action and value a role can have, and the rules |
| `create_role` / `update_role` | Create a role or change its name, description or some permissions |
| `delete_role` | Deletes a role nobody holds (preview, then `confirm: true`) |

Members are named by user id or email, roles by id or exact name.

## Permissions

- **Records** (contacts, companies, deals, activities): `view`, `edit` and `delete` are a scope, `all`, `own` (records the member owns) or `none`; `create` is true or false. Contacts, companies and deals also have `import` and `export`.
- **Admin areas**: `members`, `roles`, `settings`, `marketing`, each `{ manage: true|false }`. `settings.manage` covers pipelines, fields, lists, sources, tags, automations, shared views, API keys and webhooks; `marketing.manage` covers connectors.
- **Channels**: `whatsapp` `{ view, reply }`; `email` `{ view: all|own|none, reply }`; `calendars` `{ view: all|own }`.

ENUM One keeps a role coherent: edit and delete never reach further than view, a role that can't view an object can't create, import or export it, import needs create, and reply needs view. `create_role` and `update_role` return the permissions as saved, so read them back to the member.

`update_role` changes only what `permissions` names, e.g. `{ "deals": { "edit": "all" } }`. A change applies at once to everyone with the role.

## How to work

1. **Seats.** Invitations and reactivations use a seat. If the plan is full, the tool says so: pass it on, and suggest revoking an invitation or removing someone only if the member asks.
2. **Invites.** Check `list_members` first; someone already in the organization can't be invited. If `emailed` is false, the platform's email isn't set up: give the member the `link` to share themselves.
3. **Pausing vs removing.** Prefer `deactivate_member` when someone is leaving for a while or the member is unsure. Removing needs a new invitation to come back.
4. **New roles.** Call `describe_permissions`, propose the role to the member in plain words (what it sees, what it edits, which admin areas), then `create_role`.
5. **Deleting a role.** Move its members to another role with `change_member_role` first.
6. **Owners.** An organization always keeps at least one owner. Only owners can grant or remove the Owner role.

Never change the member's own role or access unless they ask in so many words; ENUM One stops them removing or deactivating themselves.
