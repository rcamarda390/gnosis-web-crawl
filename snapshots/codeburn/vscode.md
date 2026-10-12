# VS Code Extension

CodeBurn in VS Code, Cursor, Windsurf, Antigravity and VSCodium.

![The CodeBurn dashboard Overview open in a VS Code editor tab, with today's spend in the status bar](https://codeburn.app/vscode-overview.jpg)

## Installation

- **VS Code**: install [CodeBurn from the Visual Studio Marketplace](https://marketplace.visualstudio.com/items?itemName=codeburn.codeburn), or search for `codeburn.codeburn` in the Extensions view.
- **Cursor, Windsurf, Antigravity and VSCodium**: install [CodeBurn from Open VSX](https://open-vsx.org/extension/codeburn/codeburn), which these editors use for their extension search.

Nothing else needs to be installed. The CodeBurn CLI ships inside the extension and runs on the editor's own Node.js. Current VS Code, Cursor and Antigravity ship Node 24, which is all the CLI needs.

On an older editor whose Node is below 22.13, CodeBurn looks for a Node.js 22.13 or later on your machine and uses that. If there is none, it runs on the editor's Node and says which tools it cannot read: Cursor, OpenCode and Copilot usage needs`node:sqlite`. Install Node 22 or set `codeburn.nodePath`.

## What It Shows

- **Status bar**: today's spend, with `~` when part of it is estimated. Hover for this week, this month, this workspace, the top model and every plan quota with its reset time. Click to open the dashboard.
- **Activity bar summary**: this workspace's spend, all projects for today, 7 days and this month, the top projects and models, quota bars and the Optimize findings, with quick actions.
- **Dashboard**: the full desktop dashboard in an editor tab: Overview, Sessions with the per-session [why it cost](https://codeburn.app/docs/sessions) view, Pull requests, Spend, Models, Optimize, Compare, Compare periods, Plans and Settings.
- **Workspace aware**: the dashboard opens on the current workspace's projects. Switch to all projects from the scope menu or the editor title bar. A workspace counts the sessions started in its folders or below, and a linked git worktree counts toward its main repository, the same way the CLI files it.
- **Native look**: follows your light, dark or high contrast theme, and the editor's display language (English, French, Japanese, Korean, and Simplified and Traditional Chinese).

![The CodeBurn summary in the VS Code activity bar: this workspace, all projects, top projects and models, plans and Optimize findings](https://codeburn.app/vscode-summary.jpg)

## Commands

All under **CodeBurn** in the Command Palette:

| Command | What it does |
| --- | --- |
| Open Dashboard | Opens the dashboard in an editor tab |
| Refresh | Re-reads usage for the status bar, the summary and the dashboard |
| Show Today | Opens the Overview on today |
| Show This Workspace | Scopes the dashboard to this workspace's projects |
| Show All Projects | Scopes the dashboard to every project |
| Open Optimize | Opens the Optimize findings |
| Copy Summary | Copies a plain-text summary for a chat or a standup note |
| Open Settings | Opens CodeBurn's settings |

## Settings

| Setting | Default | Description |
| --- | --- | --- |
| `codeburn.workspaceOnly` | `true` | Open the dashboard on this workspace's projects |
| `codeburn.defaultPeriod` | `today` | The period the dashboard opens on |
| `codeburn.refreshInterval` | `1m` | `manual`, `30s`, `1m`, `3m`, `5m` or `10m`. Only a focused window or a visible summary refreshes |
| `codeburn.statusBar.format` | `cost` | `cost`, `costAndQuota`, `workspace` or `hidden` |
| `codeburn.currency` | empty | A three-letter code. Changes the CodeBurn CLI's currency, shared with every CodeBurn app |
| `codeburn.provider` | `all` | Count one provider in the status bar and summary |
| `codeburn.quotaProviders` | all | Plans whose quota CodeBurn checks |
| `codeburn.nodePath` | empty | A Node.js 22.13+ to run the CLI with, if the editor's own is too old |

## Privacy

- Session logs are read locally by the bundled CLI. Your prompts, code, file names and project names never leave your machine.
- The extension has no telemetry.
- The bundled CLI makes the same few requests it makes anywhere: model prices from LiteLLM and exchange rates (for a non-USD currency), each at most once a day, and, if you use Cursor, your own usage export from cursor.com with the Cursor app's login.`"cursorSync": false` in `~/.config/codeburn/config.json`turns that off.
- Plan quotas are read from each provider's own API with the login already on your machine, the same requests the desktop app makes. Remove a provider from`codeburn.quotaProviders` to stop them.

## Works In

VS Code 1.82 or later, and the editors built on it: Cursor, Windsurf, Antigravity and VSCodium. The extension uses no proposed APIs.
