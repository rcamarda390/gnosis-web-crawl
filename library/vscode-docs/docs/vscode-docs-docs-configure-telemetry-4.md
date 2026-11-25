---
title: "Telemetry: Managing online services"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/configure/telemetry.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Telemetry: Managing online services."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-telemetry.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-telemetry-3.md
---

# Telemetry

> Source: https://code.visualstudio.com/docs/configure/telemetry.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Telemetry: Managing online services.

## Managing online services

Beyond crash reporting and telemetry, VS Code uses online services for various other purposes such as downloading product updates, finding, installing, and updating extensions, Settings Sync, or providing Natural Language Search within the Settings editor. You can choose to turn on/off features that use these services.

Please note, that turning off these features does not put VS Code into offline mode. For example, if you search for extensions in the Extensions view, VS Code still searches the online Visual Studio Marketplace. The settings ensure that VS Code does not talk to online services without you requesting it.

From File > Preferences > Settings, and type the tag @tag:usesOnlineServices. This will display all settings that control the usage of online services and you can individually switch them on or off.

online settings filter

> Note: VS Code extensions may also use online services and may not provide settings to configure the usage of these online services, or they may not register their settings to show up when searching for @tag:usesOnlineServices. Consult the specific extension's documentation to learn about its usage of online services.

### Non-Microsoft online services used by VS Code

The built-in npm support for VS Code extension sends requests to https://registry.npmjs.org and https://registry.bower.io.

The built-in TypeScript and JavaScript Language Features extension queries the @types domain at https://registry.npmjs.org.

When you use Developer: Toggle Developer Tools or Developer: Open Webview Developer Tools, VS Code may talk to Google servers to fetch data needed to launch Developer Tools.

## Extension recommendations

VS Code provides extension recommendations based on your file types, your workspace, and your environment. File type recommendations are either precomputed or dynamic. Workspace and environment recommendations are always precomputed.

If you want to know why an extension is being recommended, open the extension's detail page. You can find the recommendation reason in the page header.

extension recommendation based on files

### Precomputed recommendations

VS Code collects telemetry about which extensions are being activated for what file types and what workspaces/folders. Specific folders are identified by computing a hash of each of the folder's Git remotes.

We use this information to precompute anonymous recommendations. Precomputed recommendations are instructions that spell out under which conditions an extension should be recommended. For example, when we see an interesting correlation between two extensions A and B, one instruction might be: Recommend extension B if the user has installed extension A but not B.

Some precomputed recommendations are shipped as part of the product while additional precomputed recommendations are fetched at runtime from an online Microsoft service. VS Code independently evaluates and executes precomputed recommendations without sending any user information to any online service.

### Dynamic recommendations

When you open a file type for which VS Code does not have any precomputed recommendation, it asks the Extension Marketplace for extensions that declare that they support this file type. If the query returns extensions you don't have installed, VS Code will provide a notification.

## For extension authors

Please read the [extension guides telemetry document](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-telemetry.md).

## Related resources

* [Visual Studio Code FAQ](https://code.visualstudio.com/docs/supporting/faq.md) - Consult the Frequently Asked Questions to learn more.
* [User and Workspace Settings](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md) - Read about available options to customize VS Code.
