---
title: "git git-config: Variables (cont. 74)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-config
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-11-25"
task: "Use git git-config: Variables (cont. 74)."
relates_to:
  - by-subject/git/general/git-git-config.md
  - by-subject/git/general/git-git-config-48.md
  - by-subject/git/general/git-git-config-50.md
---

# git git-config

> Source: https://git-scm.com/docs/git-config · Verified against: git-scm.com docs Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use git git-config: Variables (cont. 74).

## Variables (cont. 74)

Number of grep worker threads to use. If unset (or set to 0), Git will use as many threads as the number of logical cores available.  grep.fullName

If set to true, enable --full-name option by default.  grep.fallbackToNoIndex

If set to true, fall back to git grep --no-index if git grep is executed outside of a git repository. Defaults to false.  gui.commitMsgWidth

Defines how wide the commit message window is in the [git-gui[1] ](/docs/git-gui). "75" is the default.  gui.diffContext

Specifies how many context lines should be used in calls to diff made by the [git-gui[1] ](/docs/git-gui). The default is "5".  gui.displayUntracked

Determines if [git-gui[1] ](/docs/git-gui) shows untracked files in the file list. The default is "true".  gui.encoding

Specifies the default character encoding to use for displaying of file contents in [git-gui[1] ](/docs/git-gui) and [gitk[1] ](/docs/gitk). It can be overridden by setting the encoding attribute for relevant files (see [gitattributes[5] ](/docs/gitattributes)). If this option is not set, the tools default to the locale encoding.  gui.matchTrackingBranch

Determines if new branches created with [git-gui[1] ](/docs/git-gui) should default to tracking remote branches with matching names or not. Default: "false".  gui.newBranchTemplate

Is used as a suggested name when creating new branches using the [git-gui[1] ](/docs/git-gui).  gui.pruneDuringFetch

"true" if [git-gui[1] ](/docs/git-gui) should prune remote-tracking branches when performing a fetch. The default value is "false".  gui.trustmtime

Determines if [git-gui[1] ](/docs/git-gui) should trust the file modification timestamp or not. By default the timestamps are not trusted.  gui.spellingDictionary

Specifies the dictionary used for spell checking commit messages in the [git-gui[1] ](/docs/git-gui). When set to "none" spell checking is turned off.  gui.fastCopyBlame

## Variables (cont. 75)

If true, git gui blame uses -C instead of -C -C for original location detection. It makes blame significantly faster on huge repositories at the expense of less thorough copy detection.  gui.copyBlameThreshold

Specifies the threshold to use in git gui blame original location detection, measured in alphanumeric characters. See the [git-blame[1] ](/docs/git-blame) manual for more information on copy detection.  gui.blamehistoryctx

Specifies the radius of history context in days to show in [gitk[1] ](/docs/gitk) for the selected commit, when the Show History Context menu item is invoked from git gui blame. If this variable is set to zero, the whole history is shown.  gui.GCWarning

Determines whether [git-gui[1] ](/docs/git-gui) should prompt for garbage collection when git detects a large number of loose objects in the repository. The default value is "true".  guitool.<name>.cmd

Specifies the shell command line to execute when the corresponding item of the [git-gui[1] ](/docs/git-gui) Tools menu is invoked. This option is mandatory for every tool. The command is executed from the root of the working directory, and in the environment it receives the name of the tool as GIT_GUITOOL, the name of the currently selected file as FILENAME, and the name of the current branch as CUR_BRANCH (if the head is detached, CUR_BRANCH is empty).  guitool.<name>.needsFile

Run the tool only if a diff is selected in the GUI. It guarantees that FILENAME is not empty.  guitool.<name>.noConsole

Run the command silently, without creating a window to display its output.  guitool.<name>.noRescan

Don’t rescan the working directory for changes after the tool finishes execution.  guitool.<name>.confirm

Show a confirmation dialog before actually running the tool.  guitool.<name>.argPrompt
