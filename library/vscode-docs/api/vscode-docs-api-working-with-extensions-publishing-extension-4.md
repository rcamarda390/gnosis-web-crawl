---
title: "Publishing Extensions: Review extension installs and ratings"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/working-with-extensions/publishing-extension.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Publishing Extensions: Review extension installs and ratings."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-working-with-extensions-publishing-extension.md
  - by-subject/vscode-docs/api/vscode-docs-api-working-with-extensions-publishing-extension-3.md
  - by-subject/vscode-docs/api/vscode-docs-api-working-with-extensions-publishing-extension-5.md
---

# Publishing Extensions

> Source: https://code.visualstudio.com/api/working-with-extensions/publishing-extension.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Publishing Extensions: Review extension installs and ratings.

## Review extension installs and ratings

The [Visual Studio Marketplace publisher management page](https://marketplace.visualstudio.com/manage) gives you access to each extension's Acquisition Trend over time, as well as Total Acquisition counts and Ratings & Reviews. To see the reports, click an extension or choose More Actions > Reports.

Marketplace extension report

## Auto-increment the extension version

When publishing an extension, you can auto-increment its version number by specifying the [SemVer](https://semver.org/)-compatible number or version (major, minor, or patch) to increment. For example, to update an extension's version from 1.0.0 to 1.1.0, you would specify:

```bash
vsce publish minor
```

or

```bash
vsce publish 1.1.0
```

Both commands will first modify the extension's package.json [version](by-subject/vscode-docs/api/vscode-docs-api-references-extension-manifest.md) attribute and then publish it with the updated version.

> [!NOTE]
> If you run vsce publish in a git repo, it will also create a version commit and tag via [npm-version](https://docs.npmjs.com/cli/version#description). The default commit message will be the extension's version, but you can supply a custom commit message using the -m flag. (The current version can be referenced from the commit message with %s).

## Unpublishing extensions

You can unpublish an extension from the [Visual Studio Marketplace publisher management page](https://marketplace.visualstudio.com/manage) by clicking More Actions > Unpublish:

Unpublish the extension via the Marketplace management page

Once unpublished, the extension's Availability status is changed to Unpublished and it will no longer be available for download from both the Marketplace and Visual Studio Code:

Unpublished extension

> [!NOTE]
> When you unpublish an extension, the Marketplace preserves the extension statistics. The extension remains publicly discoverable and available via an existing API.

## Removing extensions

You can remove an extension in two ways:

1. Automatically, using vsce with the unpublish command:

    ```bash
    vsce unpublish <publisher id>.<extension name>
    ```

1. Manually, from the [Visual Studio Marketplace publisher management page](https://marketplace.visualstudio.com/manage) by clicking More Actions > Remove:

Remove the extension via the Marketplace management page

In both cases, you will be prompted to confirm the removal by typing the extension name. Note that the removal action is irreversible.

> [!NOTE]
> When you remove an extension, the Marketplace also removes any extension statistics. You may want to unpublish your extension rather than remove it.
> Important! Extension names are unique identifiers in the Visual Studio Code Marketplace. Once an extension is removed, its extension name is permanently reserved and cannot be reused, even by the original publisher. This helps protect users from impersonation and maintains trust in the Marketplace ecosystem. Before deleting an extension, ensure that you no longer need the name, as this action is irreversible.

## Removing specific extension versions

You can remove a specific extension version from the [Visual Studio Marketplace publisher management page](https://marketplace.visualstudio.com/manage) by selecting More Actions > Reports:

Screenshot showing the More Actions menu with the Reports option in the Marketplace publisher management page

On the Manage tab, select Delete this version.

Screenshot showing the manage tab with the Delete this version button

You are prompted to confirm the removal by typing the extension name. This action is irreversible.

> [!IMPORTANT]
> Once deleted, you can't reuse this version number for a new publish. Additionally, you cannot delete the latest version of an extension.
