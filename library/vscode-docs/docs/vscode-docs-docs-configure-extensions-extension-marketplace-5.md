---
title: "Extension Marketplace: Extensions view filters"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/configure/extensions/extension-marketplace.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Extension Marketplace: Extensions view filters."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-marketplace.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-marketplace-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-marketplace-6.md
---

# Extension Marketplace

> Source: https://code.visualstudio.com/docs/configure/extensions/extension-marketplace.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Extension Marketplace: Extensions view filters.

## Extensions view filters

The Extensions view search box supports filters to help you find and manage extensions. You might have seen filters such as @installed and @recommended if you used the Show Installed Extensions and Show Recommended Extensions commands. Filters also let you sort by popularity or rating, and search by category (for example 'Linters') and tag (for example 'node'). Type @ in the extensions search box and follow the suggestions to see a complete listing of all filters and sort commands.

Screenshot showing IntelliSense suggestions for extension search filters.

You can also open the filter list from the Filter Extensions context menu.

Screenshot showing the Filter Extensions context menu in the Extensions view.

Here are some of the Extensions view filters:

* @builtin - Show extensions that come with VS Code. Grouped by type (Programming Languages, Themes, and so on).
* @deprecated - Show deprecated extensions.
* @disabled - Show disabled installed extensions.
* @enabled - Show enabled installed extensions. Extensions can be individually enabled or disabled.
* @featured - Show featured extensions.
* @installed - Show installed extensions.
* @popular - Show popular extensions.
* @recentlyPublished - Show extensions that were recently published in the Marketplace.
* @recommended - Show recommended extensions. Grouped as Workspace specific or general use.
* @updates - Show outdated installed extensions. A newer version is available on the Marketplace.
* @workspaceUnsupported - Show extensions that are not supported for this workspace.
* @category - Show extensions belonging to a specified category. For a complete list, type @category and follow the options in the suggestion list. A few supported categories:
  * @category:themes
  * @category:formatters
  * @category:linters
  * @category:snippets

You can combine filters. For example, use @installed @category:themes to view all installed themes.

## Extensions view filters (cont. 1)

If no filter is provided, the Extensions view displays the currently installed and recommended extensions.

You can run additional Extensions view commands via the ... View and More Actions button.

Screenshot showing the View and More Actions button in the Extensions view.

Through this menu, you can control extension updates, enable or disable all extensions, and use the [Extension Bisect](https://code.visualstudio.com/blogs/2021/02/16/extension-bisect) utility to isolate problematic extension behavior.

## Sorting

You can sort extensions with the @sort filter, which can take the following values:

* installs - Sort by Marketplace installation count, in descending order.
* name - Sort alphabetically by extension name.
* publishedDate - Sort by extension published date.
* rating - Sort by Marketplace rating (1-5 stars), in descending order.
* updateDate - Sort by extension last update date.

Screenshot showing extensions sorted by install count.

## Categories and tags

Extensions can set Categories and Tags that describe their features.

Screenshot showing extension categories and tags on an extension details page.

You can filter on category and tag by using category: and tag:.

Supported categories are: [AI, Azure, Chat, Data Science, Debuggers, Extension Packs, Education, Formatters, Keymaps, Language Packs, Linters, Machine Learning, Notebooks, Programming Languages, SCM Providers, Snippets, Testing, Themes, Visualization, Other]. IntelliSense in the extensions search box provides these categories.

Screenshot showing extension category suggestions for debuggers in the Extensions view.

Surround the category name in quotes if it's more than one word, for example category:"SCM Providers".

Tags can contain any string and aren't provided by IntelliSense, so review the Marketplace to find helpful tags.
