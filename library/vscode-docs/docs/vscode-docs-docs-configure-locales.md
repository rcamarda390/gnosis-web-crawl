---
title: "Display Language"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/configure/locales.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Display Language."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-locales-2.md
---

# Display Language

> Source: https://code.visualstudio.com/docs/configure/locales.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Display Language.

Visual Studio Code ships by default with English as the display language and other languages rely on Language Pack [extensions](by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-marketplace.md) available from the [Marketplace](https://marketplace.visualstudio.com/search?target=VSCode&category=Language%20Packs&sortBy=Installs).

VS Code detects the operating system's UI language and prompts you to install the appropriate Language Pack, if available on the Marketplace. Below is an example recommending a Simplified Chinese Language Pack:

Language Pack recommendation

After installing the Language Pack extension and following the prompt to restart, VS Code uses the Language Pack matching your operating system's UI language.

>Note: This article explains how to change the display language in the VS Code UI via Language Packs such as French or Chinese. If you want to add programming language support, for example for C++ or Java, refer to the [Programming Languages](https://code.visualstudio.com/docs/languages/overview.md) section of the documentation.

## Changing the Display Language

You can also override the default UI language by explicitly setting the VS Code display language using the Configure Display Language command.

Press kb(workbench.action.showCommands) to bring up the Command Palette then start typing "display" to filter and display the Configure Display Language command.

configure display language command

Press kbstyle(Enter) and a list of available languages by locale is displayed, with the active (current) language highlighted.

installed languages list

Select another language to change the display language. If the Language Pack is not yet installed, VS Code installs it. You are prompted to restart when you select a different display language.

The Configure Display Language command writes to the Runtime Configuration Arguments file argv.json in your user VS Code folder (.vscode).

The display language can also be changed by editing the argv.json file directly (Preferences: Configure Runtime Arguments) and restarting VS Code.

## Available locales

Display Language | Locale
-----------------|-------
English (US) | en
Simplified Chinese | zh-cn
Traditional Chinese | zh-tw
French | fr
German | de
Italian | it
Spanish | es
Japanese | ja
Korean | ko
Russian | ru
Portuguese (Brazil) | pt-br
Turkish | tr
Polish | pl
Czech | cs
Hungarian | hu

## Marketplace Language Packs

As described above, VS Code ships with English as the default display language, but other languages are available through [Marketplace Language Packs](https://marketplace.visualstudio.com/search?target=VSCode&category=Language%20Packs&sortBy=Installs).

You can also search for Language Packs in the Extensions view (kb(workbench.view.extensions)) by typing the language you are looking for along with category:"Language Packs".

German Language Pack

You can have multiple Language Packs installed and select the current display language with the Configure Display Language command.

## Setting the Language

If you want to use a specific language for a VS Code session, you can use the command-line switch --locale to specify a locale when you launch VS Code.

Below is an example of using the --locale command-line switch to set the VS Code display language to French:

```bash
code . --locale=fr
```

Note: You must have the appropriate Language Pack installed for the language you specify with the command-line switch. If the matching Language Pack is not installed, VS Code will display English.
