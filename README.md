<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/assets/banner-dark.svg">
  <img alt="MCP Marketplace by Usama Sarwar: MCP servers, plugins and agent skills for any AI app" src=".github/assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href=".claude-plugin/marketplace.json"><img alt="Plugins" src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FUsamaSarwar%2Fmcp%2Fmain%2F.claude-plugin%2Fmarketplace.json&query=%24.plugins.length&label=plugins&color=8A60F0&style=flat-square"></a>
  <img alt="Works with any MCP client" src="https://img.shields.io/badge/works%20with-any%20MCP%20client-606EF5?style=flat-square">
  <img alt="Claude Code plugins" src="https://img.shields.io/badge/Claude%20Code-plugins-8A60F0?style=flat-square">
  <img alt="Agent skills" src="https://img.shields.io/badge/agent-skills-8A60F0?style=flat-square">
  <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-3f3f46?style=flat-square"></a>
  <a href="CONTRIBUTING.md"><img alt="Pull requests welcome" src="https://img.shields.io/badge/PRs-welcome-22c55e?style=flat-square"></a>
</p>

<p align="center">
  <a href="https://mcp.usama.dev"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/buttons/website-dark.svg"><img src=".github/assets/buttons/website-light.svg" height="40" alt="Website"></picture></a>
  <a href="#quick-start"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/buttons/quick-start-dark.svg"><img src=".github/assets/buttons/quick-start-light.svg" height="40" alt="Quick start"></picture></a>
  <a href="#plugins"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/buttons/plugins-dark.svg"><img src=".github/assets/buttons/plugins-light.svg" height="40" alt="Plugins"></picture></a>
  <a href="CONTRIBUTING.md"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/buttons/contributing-dark.svg"><img src=".github/assets/buttons/contributing-light.svg" height="40" alt="Contributing"></picture></a>
  <a href="#contact"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/buttons/contact-dark.svg"><img src=".github/assets/buttons/contact-light.svg" height="40" alt="Contact"></picture></a>
</p>

<br>

<h2 id="quick-start"><img src=".github/assets/icons/rocket.svg" width="22" height="22" alt=""> Quick start</h2>

Every plugin works with any AI app that speaks the [Model Context Protocol](https://modelcontextprotocol.io). Pick the way that fits yours:

<table>
  <tr>
    <td width="33%" valign="top">
      <img src=".github/assets/icons/plug.svg" width="20" height="20" alt="">&nbsp; <b>Any MCP client</b><br>
      <sub>Claude, ChatGPT, Cursor, VS Code and others. Add the plugin's server address (on its card below) as a custom connector, then sign in.</sub>
    </td>
    <td width="33%" valign="top">
      <img src=".github/assets/icons/terminal.svg" width="20" height="20" alt="">&nbsp; <b>Claude Code</b><br>
      <sub>Add this marketplace once, then install the server and its skills together with <code>/plugin install</code>.</sub>
    </td>
    <td width="33%" valign="top">
      <img src=".github/assets/icons/sparkles.svg" width="20" height="20" alt="">&nbsp; <b>Any agent</b><br>
      <sub>Codex, Gemini CLI, Cursor and more can add a plugin's skills with <code>npx skills</code>.</sub>
    </td>
  </tr>
</table>

```
# Claude Code
/plugin marketplace add UsamaSarwar/mcp
/plugin install <plugin>@usamasarwar-mcp

# Skills for any agent
npx skills add https://github.com/UsamaSarwar/mcp/tree/main/<plugin>
```

<h2 id="plugins"><img src=".github/assets/icons/blocks.svg" width="22" height="22" alt=""> Plugins</h2>

<table>
  <tr>
    <td width="120" align="center">
      <a href="enum-one/"><img src="enum-one/assets/logo.svg" width="80" height="80" alt="ENUM One logo"></a>
    </td>
    <td>
      <h3><a href="enum-one/">ENUM One</a></h3>
      The Customer &amp; Revenue Operating System by Enum Digital, inside any AI app or agent: CRM, deal pipelines, inbox, reports and setup through its MCP server, with a skill for each area.
      <br><br>
      <img alt="MCP server" src="https://img.shields.io/badge/MCP-remote%20HTTP-8A60F0?style=flat-square">
      <img alt="20 skills" src="https://img.shields.io/badge/skills-20-606EF5?style=flat-square">
      <img alt="OAuth sign-in" src="https://img.shields.io/badge/auth-OAuth-3f3f46?style=flat-square">
      <br><br>
      <b>Server</b>&nbsp; <code>https://one.enumdigital.com/api/mcp</code><br>
      <b>Claude Code</b>&nbsp; <code>/plugin install enum-one@usamasarwar-mcp</code>
      <br><br>
      <a href="enum-one/"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/buttons/folder-dark.svg"><img src=".github/assets/buttons/folder-light.svg" height="34" alt="Folder"></picture></a>
      <a href="https://one.enumdigital.com/docs/mcp"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/buttons/docs-dark.svg"><img src=".github/assets/buttons/docs-light.svg" height="34" alt="Docs"></picture></a>
    </td>
  </tr>
</table>

<sub>More plugins are on the way. Each one gets its own folder, its logo and a card here.</sub>

<h2 id="whats-in-a-plugin"><img src=".github/assets/icons/package.svg" width="22" height="22" alt=""> What's in a plugin</h2>

<table>
  <tr>
    <td width="50%" valign="top">
      <img src=".github/assets/icons/server.svg" width="20" height="20" alt="">&nbsp; <b>MCP server</b><br>
      <sub>A remote MCP server any AI app can connect to, and a <code>.mcp.json</code> that wires it up in Claude Code.</sub>
    </td>
    <td width="50%" valign="top">
      <img src=".github/assets/icons/sparkles.svg" width="20" height="20" alt="">&nbsp; <b>Agent skills</b><br>
      <sub>One <code>SKILL.md</code> per area that tells the agent which tools to call, in what order, and what to confirm first.</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <img src=".github/assets/icons/terminal.svg" width="20" height="20" alt="">&nbsp; <b>One-line install</b><br>
      <sub>A server address for any MCP client, a Claude Code plugin, and a skills folder any agent can add with <code>npx skills</code>.</sub>
    </td>
    <td width="50%" valign="top">
      <img src=".github/assets/icons/book-open.svg" width="20" height="20" alt="">&nbsp; <b>Logo and docs</b><br>
      <sub>A README with install steps and the skill list, and the tool's logo in <code>assets/</code>.</sub>
    </td>
  </tr>
</table>

<h2 id="repository-layout"><img src=".github/assets/icons/folder-tree.svg" width="22" height="22" alt=""> Repository layout</h2>

```
.claude-plugin/marketplace.json     the marketplace: one entry per plugin folder
<plugin>/
├── .claude-plugin/plugin.json      name, version, description
├── .mcp.json                       the tool's MCP server
├── assets/logo.svg                 the logo shown in the docs
├── skills/<skill>/SKILL.md         one folder per skill
├── README.md
└── LICENSE                         optional; the root LICENSE applies otherwise
```

<h2 id="community"><img src=".github/assets/icons/users.svg" width="22" height="22" alt=""> Community</h2>

<p align="center">
  <a href="CONTRIBUTING.md"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/cards/contributing-dark.svg"><img src=".github/assets/cards/contributing-light.svg" width="32%" alt="Contributing: report a bug, suggest a skill or add a new plugin"></picture></a>
  <a href="SECURITY.md"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/cards/security-dark.svg"><img src=".github/assets/cards/security-light.svg" width="32%" alt="Security: report vulnerabilities privately"></picture></a>
  <a href="CODE_OF_CONDUCT.md"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/cards/code-of-conduct-dark.svg"><img src=".github/assets/cards/code-of-conduct-light.svg" width="32%" alt="Code of conduct: be kind, assume good intent"></picture></a>
</p>

<h2 id="license"><img src=".github/assets/icons/scale.svg" width="22" height="22" alt=""> License</h2>

[MIT](LICENSE), unless a plugin's folder has its own LICENSE. Each tool's name and logo belong to its owner: ENUM One and its logo belong to Enum Digital. Icons are from [Lucide](https://lucide.dev) ([ISC](.github/assets/LUCIDE-LICENSE)).

<br>

<h2 id="contact"><img src=".github/assets/icons/users.svg" width="22" height="22" alt=""> Contact</h2>

MCP Marketplace is an independent project by **Usama Sarwar**.

<p>
  <a href="mailto:contact@usama.dev"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/buttons/email-dark.svg"><img src=".github/assets/buttons/email-light.svg" height="40" alt="Email contact@usama.dev"></picture></a>
  <picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/buttons/whatsapp-dark.svg"><img src=".github/assets/buttons/whatsapp-light.svg" height="40" alt="WhatsApp @UsamaSarwar"></picture>
  <a href="https://www.usama.dev"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/buttons/usama-dev-dark.svg"><img src=".github/assets/buttons/usama-dev-light.svg" height="40" alt="Website www.usama.dev"></picture></a>
  <a href="https://github.com/UsamaSarwar"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/buttons/github-dark.svg"><img src=".github/assets/buttons/github-light.svg" height="40" alt="GitHub @UsamaSarwar"></picture></a>
</p>

For a problem with a plugin, please [open an issue](https://github.com/UsamaSarwar/mcp/issues/new/choose) so others can find the answer too. Security problems go through [SECURITY.md](SECURITY.md).

<br>

<p align="center"><sub>Built and maintained by <a href="https://www.usama.dev">Usama Sarwar</a> · <a href="https://mcp.usama.dev">mcp.usama.dev</a></sub></p>
