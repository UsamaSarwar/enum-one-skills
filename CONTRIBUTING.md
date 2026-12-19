# Contributing

Thanks for helping. This repo holds MCP servers, Claude Code plugins and agent skills, one folder per tool.

## Layout

```
.claude-plugin/marketplace.json   the marketplace: one entry per tool folder
<tool>/
  .claude-plugin/plugin.json      plugin name, version, description
  .mcp.json                       the tool's MCP server, if it has one
  skills/<skill>/SKILL.md         one folder per skill
  README.md                       what it does and how to install it
  LICENSE                         optional; the root LICENSE applies otherwise
```

## Report a bug or ask for something

Open an issue with the bug report or feature request form, and pick the tool it's about. For ENUM One itself (the app, not this plugin), use the in-app support or the docs at https://one.enumdigital.com/docs.

Never paste API keys, MCP keys, tokens or customer data into an issue.

## Pull requests

1. Fork the repo and make a branch.
2. Keep each pull request to one tool.
3. Check the plugin and the marketplace still load:
   ```
   claude plugin validate .
   claude plugin validate ./<tool>
   ```
   Then try it locally: `/plugin marketplace add ./` and `/plugin install <tool>@usamasarwar-mcp`.
4. Bump `version` in the tool's `plugin.json` and its marketplace entry when its behaviour changes.
5. Open the pull request and fill in the template.

### The enum-one folder

`enum-one/` is generated from the ENUM One source and replaced on each release. Pull requests to it are welcome: they're copied into the source, so the next release keeps your change.

### Writing skills

- `SKILL.md` starts with front matter holding `name` (the folder name) and a `description` that says when to use the skill.
- Write for the agent that reads it: what to call, in what order, and what to confirm with the person first.
- Name only tools the MCP server really has, and keep secrets out of examples.

## Adding a tool

Add a folder with the layout above, add its entry to `.claude-plugin/marketplace.json` (`"source": "./<tool>"`) and a section to the root README.

By contributing you agree your work is licensed under the folder's license (MIT unless the folder says otherwise).
