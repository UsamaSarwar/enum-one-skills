<p align="center">
  <img src="assets/logo.svg" alt="ENUM One logo" width="96" height="96">
</p>

<h1 align="center">ENUM One for Claude</h1>

<p align="center">
  The Customer &amp; Revenue Operating System by Enum Digital, inside your AI agent.<br>
  CRM, deal pipelines, inbox, reports and setup through the ENUM One MCP server, with a skill for each area.
</p>

<p align="center">
  <img alt="Version 0.1.0" src="https://img.shields.io/badge/version-0.1.0-606EF5?style=flat-square">
  <img alt="MCP server" src="https://img.shields.io/badge/MCP-remote%20HTTP-8A60F0?style=flat-square">
  <img alt="20 skills" src="https://img.shields.io/badge/skills-20-8A60F0?style=flat-square">
  <img alt="MIT license" src="https://img.shields.io/badge/license-MIT-3f3f46?style=flat-square">
</p>

<p align="center">
  <a href="https://one.enumdigital.com/docs/mcp"><b>Docs</b></a> ·
  <a href="#install"><b>Install</b></a> ·
  <a href="#skills"><b>Skills</b></a>
</p>

## Install

**Claude Code**

```
/plugin marketplace add UsamaSarwar/mcp
/plugin install enum-one@usamasarwar-mcp
```

The plugin adds the ENUM One MCP server (`https://one.enumdigital.com/api/mcp`). Sign in when Claude Code asks.

**Other agents** can install the skills alone:

```
npx skills add https://github.com/UsamaSarwar/mcp/tree/main/enum-one
```

**Claude, ChatGPT and Cursor** don't need this folder: add the MCP server as a connector and the same skills come with it as prompts. Steps for each app are in the [docs](https://one.enumdigital.com/docs/mcp).

## What's inside

| File | What it is |
|---|---|
| `.claude-plugin/plugin.json` | Plugin name, version and description |
| `.mcp.json` | The ENUM One MCP server, signed in with OAuth |
| `skills/` | 20 skills, one per area |
| `assets/logo.svg` | The ENUM One app icon |

## Skills

| Skill | Area |
|---|---|
| `enum-one` | Overview: start here |
| `enum-one-activities` | Activities |
| `enum-one-apps` | Apps |
| `enum-one-automation-setup` | Automation setup |
| `enum-one-billing` | Billing |
| `enum-one-calendar` | Calendar |
| `enum-one-configuration` | Configuration |
| `enum-one-crm` | CRM |
| `enum-one-data-migration` | Data migration |
| `enum-one-data-model` | Data model |
| `enum-one-inbox` | Inbox |
| `enum-one-insights` | Insights |
| `enum-one-integrations` | Integrations |
| `enum-one-onboarding` | Onboarding |
| `enum-one-pipeline-design` | Pipeline design |
| `enum-one-team-access` | Team access |
| `enum-one-views` | Views |
| `enum-one-visitor` | Visitor |
| `enum-one-website-tracking` | Website tracking |
| `enum-one-workspace-setup` | Workspace setup |

Every change goes through the member's own sign-in, roles and plan. Deletes, sends and credential changes show a preview first and need the member's confirmation.

---

<sub>This folder is generated from the ENUM One source, so changes made here are overwritten. MIT licensed, see [LICENSE](LICENSE). ENUM One and its logo belong to Enum Digital.</sub>
