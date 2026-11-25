---
title: "Settings"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/ux-guidelines/settings.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Settings."
relates_to:
---

# Settings

> Source: https://code.visualstudio.com/api/ux-guidelines/settings.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Settings.

[Settings](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md) are how a user can configure your extension. Settings can be input boxes, booleans, dropdowns, lists, key/value pairs. If your extension requires the user to configure specific settings, you can open the Settings UI and query your extension setting via the setting ID.

✔️ Do

* Add default values to each setting
* Add clear descriptions to each setting
* Link to documentation for complicated settings
* Link to additional settings that are related
* Link to setting IDs when needing the user to configure specific settings

❌ Don't

* Create your own settings page/webview
* Create long descriptions

Settings

*This example links to a specific setting using the setting ID.*

## Links

* [Configuration contribution point](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)
