---
title: "Product Icon Theme: Develop and test"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/product-icon-theme.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Product Icon Theme: Develop and test."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-product-icon-theme.md
---

# Product Icon Theme

> Source: https://code.visualstudio.com/api/extension-guides/product-icon-theme.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Product Icon Theme: Develop and test.

## Develop and test

VS Code has built-in editing support for the package.json file as well as for product icon theme files. To get that, your theme file name needs to end with product-icon-theme.json. This enables code completion on all properties including the known icon IDs as well as hovers and validation.

To try out a product icon theme, open the extension folder in VS Code and press kb(workbench.action.debug.start). This will run the extension in an extension development host window. The window has your extension enabled and the extension will automatically switch to the first product icon theme.

Also, the theme file is watched for changes and updates to the icons will be applied automatically whenever the theme file is modified. As you work on the product icon definition file, you will see the changes live on save.

To switch between product icon themes, use the command Preferences: Product Icon Theme.

To find out which icon is used at a certain location in the VS Code UI, open Developer Tools by running Help > Toggle Developer Tools and then:

- Click on the Developer Tools inspect tool in the upper left.
- Move the mouse over the icon to inspect.
- If the icon's class name is codicon.codicon-remote, then the icon ID is remote.

dev tools inspect tool

## Sample

The [Product Color Theme sample](https://github.com/microsoft/vscode-extension-samples/tree/main/product-icon-theme-sample) can be used as a playground.
