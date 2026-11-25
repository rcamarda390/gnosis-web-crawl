---
title: "Publishing Extensions: Visual Studio Code compatibility"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/working-with-extensions/publishing-extension.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Publishing Extensions: Visual Studio Code compatibility."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-working-with-extensions-publishing-extension.md
  - by-subject/vscode-docs/api/vscode-docs-api-working-with-extensions-publishing-extension-5.md
  - by-subject/vscode-docs/api/vscode-docs-api-working-with-extensions-publishing-extension-7.md
---

# Publishing Extensions

> Source: https://code.visualstudio.com/api/working-with-extensions/publishing-extension.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Publishing Extensions: Visual Studio Code compatibility.

## Visual Studio Code compatibility

When authoring an extension, you must specify the versions of VS Code your extension is compatible with. To do this, use the engines.vscode property inside package.json:

```json
{
  "engines": {
    "vscode": "^1.8.0"
  }
}
```

- A value of 1.8.0 (without caret) means that your extension is compatible only with VS Code 1.8.0.
- A value of ^1.8.0 means that your extension is compatible with VS Code 1.8.0 and onwards, including 1.8.1, 1.9.0, etc.

You can use the engines.vscode property to ensure the extension only gets installed for clients that contain the API you depend on. This mechanism plays well both with Stable and Insiders releases.

For example, imagine that the latest Stable version of VS Code is 1.8.0. During the development of version 1.9.0, a new API was introduced and made available in the Insider release through the version 1.9.0-insider. If you want to publish an extension version that benefits from this API, you should indicate a version dependency of ^1.9.0. In this way, your new extension version will only be available on VS Code >=1.9.0 (in other words, users with the current Insiders release). Users with the VS Code Stable will only get the update when the Stable release reaches version 1.9.0.

To target an Insiders build by date, append a date tag in YYYYMMDD format to the version. VS Code 1.57 and later enforce the date tag. Earlier versions evaluate only the numeric portion of the version. For example, ^1.56.0-20210428 targets VS Code 1.56 or later builds created on or after 0:00 UTC on April 28, 2021.

## Marketplace integration

You can customize how your extension looks in the Visual Studio Marketplace. See the [Go extension](https://marketplace.visualstudio.com/items/golang.go) for an example.

Here are some tips for making your extension look great on the Marketplace:

- Add a README.md file to the root of your extension with the content you want to show on the extension's Marketplace page.

  > [!NOTE]
  > If you have a repository property in your package.json that points to a public GitHub repository, vsce will automatically detect it and adjust relative links accordingly, using the main branch by default. You can override this with the --githubBranch flag when running vsce package or vsce publish. You can also set base URLs for links and images with the --baseContentUrl and --baseImagesUrl flags.

- Add a LICENSE file to the root of your extension with the information about the extension's license.
- Add a CHANGELOG.md file to the root of your extension with the information about the history of the changes for your extension.
- Add a SUPPORT.md file to the root of your extension with the information about how to get support for your extension.
- Set the banner background color on the Marketplace page by specifying the corresponding hex value via the galleryBanner.color property in package.json.
- Set an icon by specifying a relative path to a PNG file of at least 128x128px included in your extension via the icon property in package.json.

See more information in [Marketplace Presentation Tips](by-subject/vscode-docs/api/vscode-docs-api-references-extension-manifest.md).
