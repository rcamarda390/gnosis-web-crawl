---
title: "git git-config: Variables (cont. 76)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-config
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-11-25"
task: "Use git git-config: Variables (cont. 76)."
relates_to:
  - by-subject/git/general/git-git-config.md
  - by-subject/git/general/git-git-config-49.md
  - by-subject/git/general/git-git-config-51.md
---

# git git-config

> Source: https://git-scm.com/docs/git-config · Verified against: git-scm.com docs Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use git git-config: Variables (cont. 76).

## Variables (cont. 76)

Request a string argument from the user, and pass it to the tool through the ARGS environment variable. Since requesting an argument implies confirmation, the confirm option has no effect if this is enabled. If the option is set to true, yes, or 1, the dialog uses a built-in generic prompt; otherwise the exact value of the variable is used.  guitool.<name>.revPrompt

Request a single valid revision from the user, and set the REVISION environment variable. In other aspects this option is similar to argPrompt, and can be used together with it.  guitool.<name>.revUnmerged

Show only unmerged branches in the revPrompt subdialog. This is useful for tools similar to merge or rebase, but not for things like checkout or reset.  guitool.<name>.title

Specifies the title to use for the prompt dialog. The default is the tool name.  guitool.<name>.prompt

Specifies the general prompt string to display at the top of the dialog, before subsections for argPrompt and revPrompt. The default value includes the actual command.  help.browser

Specify the browser that will be used to display help in the web format. See [git-help[1] ](/docs/git-help).  help.format

Override the default help format used by [git-help[1] ](/docs/git-help). Values man, info, web and html are supported. man is the default. web and html are the same.  help.autoCorrect

If git detects typos and can identify exactly one valid command similar to the error, git will try to suggest the correct command or even run the suggestion automatically. Possible config values are:

-

0, "false", "off", "no", "show": show the suggested command (default).
-

1, "true", "on", "yes", "immediate": run the suggested command immediately.
-

positive number > 1: run the suggested command after specified deciseconds (0.1 sec).
-

"never": don’t run or show any suggested command.
-

"prompt": show the suggestion and prompt for confirmation to run the command.     help.htmlPath

## Variables (cont. 77)

Specify the path where the HTML documentation resides. File system paths and URLs are supported. HTML pages will be prefixed with this path when help is displayed in the web format. This defaults to the documentation path of your Git installation.

  hook.<friendly-name>.command

The command to execute for hook.<friendly-name>. <friendly-name> is a unique name that identifies this hook. The hook events that trigger the command are configured with hook.<friendly-name>.event. The value can be an executable path or a shell oneliner. If more than one value is specified for the same <friendly-name>, only the last value parsed is used. See [git-hook[1] ](/docs/git-hook).  hook.<friendly-name>.event

The hook events that trigger hook.<friendly-name>. The value is the name of a hook event, like "pre-commit" or "update". (See [githooks[5] ](/docs/githooks) for a complete list of hook events.) On the specified event, the associated hook.<friendly-name>.command is executed. This is a multi-valued key. To run hook.<friendly-name> on multiple events, specify the key more than once. An empty value resets the list of events, clearing any previously defined events for hook.<friendly-name>. See [git-hook[1] ](/docs/git-hook).

The <friendly-name> must not be the same as a known hook event name (e.g. do not use hook.pre-commit.event). Using a known event name as a friendly-name is a fatal error because it creates an ambiguity with hook.<event>.enabled and hook.<event>.jobs. For unknown event names, a warning is issued when <friendly-name> matches the event value.   hook.<friendly-name>.enabled

Whether the hook hook.<friendly-name> is enabled. Defaults to true. Set to false to disable the hook without removing its configuration. This is particularly useful when a hook is defined in a system or global config file and needs to be disabled for a specific repository. See [git-hook[1] ](/docs/git-hook).  hook.<friendly-name>.parallel
