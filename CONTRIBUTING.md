<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/assets/header-contributing-dark.svg">
  <img alt="Contributing: report bugs, suggest skills, and add new tools to the marketplace" src=".github/assets/header-contributing-light.svg" width="100%">
</picture>

Thanks for helping. This repo holds MCP servers, plugins and agent skills that work with any AI app, one folder per tool.

<p>
  <a href="#report-a-bug-or-ask-for-something"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/buttons/report-dark.svg"><img src=".github/assets/buttons/report-light.svg" height="40" alt="Report or suggest"></picture></a>
  <a href="#pull-requests"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/buttons/pull-requests-dark.svg"><img src=".github/assets/buttons/pull-requests-light.svg" height="40" alt="Pull requests"></picture></a>
  <a href="#writing-skills"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/buttons/writing-skills-dark.svg"><img src=".github/assets/buttons/writing-skills-light.svg" height="40" alt="Writing skills"></picture></a>
  <a href="#adding-a-plugin"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/buttons/adding-a-plugin-dark.svg"><img src=".github/assets/buttons/adding-a-plugin-light.svg" height="40" alt="Adding a plugin"></picture></a>
</p>

<h2 id="report-a-bug-or-ask-for-something"><img src=".github/assets/icons/map.svg" width="22" height="22" alt=""> Report a bug or ask for something</h2>

Open an issue with the **Bug report** or **Feature request** form and pick the plugin it's about. For a problem in the tool itself rather than its plugin (for example the ENUM One app), use that tool's own support or docs.

<a href="https://github.com/UsamaSarwar/mcp/issues/new/choose"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/buttons/new-issue-dark.svg"><img src=".github/assets/buttons/new-issue-light.svg" height="40" alt="Open an issue"></picture></a>

> [!CAUTION]
> Never paste API keys, MCP keys, tokens or customer data into an issue. Report security problems privately, as [SECURITY.md](SECURITY.md) explains.

<h2 id="pull-requests"><img src=".github/assets/icons/git-pull-request.svg" width="22" height="22" alt=""> Pull requests</h2>

1. Fork the repo and make a branch.
2. Keep each pull request to one plugin.
3. Check the marketplace and the plugin still load:
   ```
   claude plugin validate .
   claude plugin validate ./<plugin>
   ```
4. Try it locally in Claude Code:
   ```
   /plugin marketplace add ./
   /plugin install <plugin>@usamasarwar-mcp
   ```
5. Bump `version` in the plugin's `plugin.json` and its marketplace entry when its behaviour changes.
6. Open the pull request and fill in the template.

> [!NOTE]
> `enum-one/` is generated from the ENUM One source and replaced on each release. Pull requests to it are welcome: they're copied into the source, so the next release keeps your change.

<h2 id="writing-skills"><img src=".github/assets/icons/sparkles.svg" width="22" height="22" alt=""> Writing skills</h2>

- `SKILL.md` starts with front matter holding `name` (the folder name) and a `description` that says when to use the skill.
- Write for the agent that reads it: what to call, in what order, and what to confirm with the person first.
- Name only tools the MCP server really has, and keep secrets out of examples.
- Ask before anything that deletes, sends or changes access.

<h2 id="adding-a-plugin"><img src=".github/assets/icons/blocks.svg" width="22" height="22" alt=""> Adding a plugin</h2>

1. Add a folder named after the plugin, with this layout:
   ```
   <plugin>/
   ├── .claude-plugin/plugin.json      name, version, description
   ├── .mcp.json                       the tool's MCP server, if it has one
   ├── assets/logo.svg                 square logo, SVG (or a PNG of at least 256 × 256)
   ├── skills/<skill>/SKILL.md
   ├── README.md                       logo, install steps, skill list
   └── LICENSE                         optional; the root LICENSE applies otherwise
   ```
2. Add its entry to [`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json):
   ```json
   { "name": "<plugin>", "source": "./<plugin>", "description": "…", "version": "0.1.0" }
   ```
3. Add its card to the **Plugins** table in the [README](README.md), with the logo:
   ```html
   <tr>
     <td width="120" align="center">
       <a href="<plugin>/"><img src="<plugin>/assets/logo.svg" width="80" height="80" alt="<Tool> logo"></a>
     </td>
     <td>
       <h3><a href="<plugin>/"><Tool></a></h3>
       One sentence on what it lets an agent do.
       <br><br>
       <b>Server</b>&nbsp; <code>https://…/mcp</code><br>
       <b>Claude Code</b>&nbsp; <code>/plugin install <plugin>@usamasarwar-mcp</code>
       <br><br>
       <a href="<plugin>/"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/buttons/folder-dark.svg"><img src=".github/assets/buttons/folder-light.svg" height="34" alt="Folder"></picture></a>
       <a href="https://…"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/buttons/docs-dark.svg"><img src=".github/assets/buttons/docs-light.svg" height="34" alt="Docs"></picture></a>
     </td>
   </tr>
   ```
4. Add the plugin to the **Plugin** dropdown in [`.github/ISSUE_TEMPLATE/bug_report.yml`](.github/ISSUE_TEMPLATE/bug_report.yml) and [`feature_request.yml`](.github/ISSUE_TEMPLATE/feature_request.yml).

Banners, page headers and section icons are built by `python3 .github/assets/generate.py`; edit that script rather than the SVGs.

The site at https://mcp.usama.dev is built from the marketplace and each plugin folder by `node scripts/build-site.mjs`, so a new plugin appears there on its own. Raising a plugin's `version` in the marketplace publishes a GitHub release tagged `<plugin>@<version>`. A plugin that runs a local MCP server (started with `npx`) also has a `package.json` in its folder, with the same version; the release publishes it to npm under `@usamasarwar/<plugin>`.

Use a logo only if you own it or its owner allows it, and don't change its colours or shape.

<h2 id="license"><img src=".github/assets/icons/scale.svg" width="22" height="22" alt=""> License</h2>

By contributing you agree your work is licensed under the plugin folder's license (MIT unless the folder says otherwise).
