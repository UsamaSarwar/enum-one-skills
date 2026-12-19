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
  <a href="https://mcp.usama.dev"><b>Website</b></a> ·
  <a href="#quick-start"><b>Quick start</b></a> ·
  <a href="#plugins"><b>Plugins</b></a> ·
  <a href="#whats-in-a-plugin"><b>What's in a plugin</b></a> ·
  <a href="#repository-layout"><b>Layout</b></a> ·
  <a href="CONTRIBUTING.md"><b>Contributing</b></a> ·
  <a href="#contact"><b>Contact</b></a>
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
      <a href="enum-one/">Folder</a> · <a href="https://one.enumdigital.com/docs/mcp">Docs</a>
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

<table>
  <tr>
    <td width="33%" valign="top">
      <img src=".github/assets/icons/git-pull-request.svg" width="20" height="20" alt="">&nbsp; <a href="CONTRIBUTING.md"><b>Contributing</b></a><br>
      <sub>Report a bug, suggest a skill or add a new plugin.</sub>
    </td>
    <td width="33%" valign="top">
      <img src=".github/assets/icons/shield-check.svg" width="20" height="20" alt="">&nbsp; <a href="SECURITY.md"><b>Security</b></a><br>
      <sub>Report vulnerabilities privately, never in a public issue.</sub>
    </td>
    <td width="33%" valign="top">
      <img src=".github/assets/icons/heart-handshake.svg" width="20" height="20" alt="">&nbsp; <a href="CODE_OF_CONDUCT.md"><b>Code of conduct</b></a><br>
      <sub>Be kind, assume good intent, keep it about the work.</sub>
    </td>
  </tr>
</table>

<h2 id="license"><img src=".github/assets/icons/scale.svg" width="22" height="22" alt=""> License</h2>

[MIT](LICENSE), unless a plugin's folder has its own LICENSE. Each tool's name and logo belong to its owner: ENUM One and its logo belong to Enum Digital. Icons are from [Lucide](https://lucide.dev) ([ISC](.github/assets/LUCIDE-LICENSE)).

<br>

<h2 id="contact"><img src=".github/assets/icons/users.svg" width="22" height="22" alt=""> Contact</h2>

MCP Marketplace is an independent project by **Usama Sarwar**.

| | |
|---|---|
| Email | [contact@usama.dev](mailto:contact@usama.dev) |
| WhatsApp | @UsamaSarwar |
| Website | [www.usama.dev](https://www.usama.dev) |
| GitHub | [@UsamaSarwar](https://github.com/UsamaSarwar) |

For a problem with a plugin, please [open an issue](https://github.com/UsamaSarwar/mcp/issues/new/choose) so others can find the answer too. Security problems go through [SECURITY.md](SECURITY.md).

<br>

<p align="center"><sub>Built and maintained by <a href="https://www.usama.dev">Usama Sarwar</a> · <a href="https://mcp.usama.dev">mcp.usama.dev</a></sub></p>
