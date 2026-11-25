---
title: "Plugins"
category: customization
audience: agent
tags: ["cline"]
source_url: https://docs.cline.bot/customization/plugins.md
last_reviewed: 2026-11-25
verified_against: "docs.cline.bot snapshot 2026-11-25"
task: "Use Plugins."
relates_to:
  - by-subject/cline/customization/cline-customization-plugins-2.md
---

# Plugins

> Source: https://docs.cline.bot/customization/plugins.md · Verified against: docs.cline.bot snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Plugins.

> Install and manage plugins that extend Cline with custom tools, hooks, and capabilities.

> [!WARNING]
>
> This feature currently only applies to Cline SDK, CLI, and Kanban. This feature is not applicable on VSCode and JetBrains Extension for now.

Plugins extend Cline with custom tools, lifecycle hooks, slash commands, and more. They can be installed globally (available in all sessions) or per-project.

## Installing Plugins via CLI

The cline plugin install command installs plugins from four source types:

> [tab] File URL
>
> ```bash theme={"system"}
> cline plugin install https://github.com/owner/repo/blob/main/plugins/my-plugin.ts
> cline plugin install https://raw.githubusercontent.com/owner/repo/main/plugins/my-plugin.ts
> ```
>
> File URLs install a single .ts or .js plugin file directly. GitHub blob and raw URLs are supported, and remote plugin file URLs must use https://.

> [tab] Git Repository
>
> ```bash theme={"system"}
> cline plugin install https://github.com/owner/repo.git
> cline plugin install git@github.com:owner/repo.git
> ```
>
> The installer clones the repository, installs production dependencies, and registers the plugin entry files.
>
> To install a specific branch or tag, append @ref:
>
> ```bash theme={"system"}
> cline plugin install https://github.com/owner/repo.git@v1.2.0
> cline plugin install https://github.com/owner/repo.git@main
> ```

> [tab] npm Package
>
> ```bash theme={"system"}
> cline plugin install npm:@scope/my-plugin
> cline plugin install --npm my-plugin
> ```

> [tab] Local Path
>
> ```bash theme={"system"}
> cline plugin install ./my-plugin
> cline plugin install ~/plugins/my-tool
> cline plugin install /absolute/path/to/plugin.ts
> ```
>
> Local installs copy the file or directory into the plugin store. Both single .ts/.js files and directories with a package.json are supported.

Additional flags:

| Flag | Description |
| - | - |
| --force | Replace an existing install for the same source |
| --json | Output the result as JSON (useful for scripting) |
| --cwd <path> | Install to <path>/.cline/plugins instead of the global directory |

After installation, confirm the plugin is loaded by running cline config and checking the plugin tab.

## Example: TypeScript Navigation Plugin

The [typescript-lsp-plugin](https://github.com/cline/typescript-lsp-plugin) is a good reference for how plugins work. It adds a goto_definition tool that uses the TypeScript Language Service API to resolve symbol definitions through imports, re-exports, and type aliases.

Install it with:

```bash theme={"system"}
cline plugin install https://github.com/cline/typescript-lsp-plugin.git
```

Once installed, Cline can call goto_definition with a file path and line number to find where symbols are defined, which is much more precise than text search.
