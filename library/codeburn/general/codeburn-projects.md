---
title: "Projects"
category: general
audience: agent
tags: ["codeburn"]
source_url: https://codeburn.app/docs/projects
last_reviewed: 2026-11-25
verified_against: "codeburn.app/docs snapshot 2026-10-12"
task: "Use Projects."
relates_to:
---

# Projects

> Source: https://codeburn.app/docs/projects · Verified against: codeburn.app/docs snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Projects.

One project per git repository, however many checkouts you work in.

## How projects are grouped

- By git repository: clones and worktrees that share an origin remote are one project everywhere: the CLI, the desktop app, the menu bar and the VS Code extension. git@github.com:o/r.git and https://github.com/o/r count as the same remote.
- Deleted folders: a deleted folder with no recorded remote joins a repository when it sat next to one of its checkouts and was named after it, such as app-fix next to app. The desktop app marks such rows "matched by folder name".
- Other folders: a folder that is not a git checkout stays its own project, unless you link it (see below). Folders under the system temp folder (such as /tmp) that are not in a repository are grouped into one Temporary folders project.

## project link

```
codeburn project link ~/crewroom crewroom   # put a folder in a repository project
codeburn project unlink ~/crewroom          # remove the link
codeburn project links                      # list links
codeburn project links --format json
```

A link puts a folder, and everything under it, in a repository project. The project name is the one the project list shows: the repository name, or org/repo when two repositories share a name. The target must be a git repository CodeBurn has already seen. If the name matches nothing, CodeBurn suggests close names. Links are stored in ~/.config/codeburn/config.json.

## Scoping reports to projects

- Command line: --project <name> and --exclude <name> work on sessions, models, compare, audit, overview and other reports, and can be repeated. See [Filtering](by-subject/codeburn/general/codeburn-filtering.md).
- Project picker: in the desktop top bar. Pick one project and every report is scoped to it until you choose All projects or restart the app. The list is sorted by cost and has a search box. Picking one checkout covers its whole repository.
- Projects pane: in desktop Settings. It chooses which projects the app shows. Hidden projects keep being tracked and are only hidden from the screens. A full path hides that project and anything inside it. A plain word hides every project it appears in, so "my-company" also covers its worktrees. While something is hidden, the Combined device scope is off, because paired devices report unfiltered usage.

In the VS Code extension the dashboard opens on the current workspace's projects. See [VS Code Extension](by-subject/codeburn/general/codeburn-vscode.md).

## By branch

The desktop Spend section has a By branch lens: spend per project and branch, with a project picker. Open a branch to see its sessions, with provider, working directory, models, tokens and worktree.

- Branches come from the git branch Claude Code records on each turn, carried forward until it changes. Other providers do not record a branch.
- Spend before the first recorded branch in a session shows as "Unknown, before first branch".
- A session that switched branches appears on each one, so the rows are not summed.

```
codeburn spend --format branch-json
```

The same data as JSON, with the usual period, provider and project filters.
