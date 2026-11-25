---
title: "Publishing Extensions: Platform-specific extensions"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/working-with-extensions/publishing-extension.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Publishing Extensions: Platform-specific extensions."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-working-with-extensions-publishing-extension.md
  - by-subject/vscode-docs/api/vscode-docs-api-working-with-extensions-publishing-extension-8.md
  - by-subject/vscode-docs/api/vscode-docs-api-working-with-extensions-publishing-extension-10.md
---

# Publishing Extensions

> Source: https://code.visualstudio.com/api/working-with-extensions/publishing-extension.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Publishing Extensions: Platform-specific extensions.

## Platform-specific extensions

You can publish your extension's VSIX package for each platform (Windows, Linux, macOS) VS Code is running on. We call such extensions platform-specific.

Starting with version 1.61.0, VS Code looks for the extension package that matches the current platform.

Platform-specific extensions are useful if your extension has platform-specific libraries or dependencies, so you can control the exact binaries that are included in a platform package. A common use case is the use of native node modules.

Platform-specific extensions are published as separate packages containing platform-specific content. You can specify the target platform by passing the --target flag, as shown below. If you don't pass this flag, that package will be used as a fallback for all platforms that have no platform-specific package.

The currently available platforms are: win32-x64, win32-arm64, linux-x64, linux-arm64, linux-armhf, alpine-x64, alpine-arm64, darwin-x64, darwin-arm64 and web.

If you want a platform-specific extension to also support running in the browser as a [web extension](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-web-extensions.md), it must target the web platform when publishing. The web platform respects the browser entry point in the package.json. To disable the extension capabilities that are not supported in the web, we recommend using when clauses in the package.json instead of shipping separate package.json for the web platform or removing parts of the VSIX that do not work in the web.

#### Publishing

Starting from version 1.99.0, [vsce](https://github.com/microsoft/vscode-vsce) supports a --target parameter that allows you to specify the target platform while packaging and publishing a VSIX.

Here's how you can publish a VSIX for the win32-x64 and win32-arm64 platforms:

```bash
vsce publish --target win32-x64 win32-arm64
```

## Platform-specific extensions (cont. 1)

Alternatively, you can also use the --target flag when packaging to create a platform-specific VSIX. For example, to package a VSIX for the win32-x64 platform and then publish it:

```bash
vsce package --target win32-x64
vsce publish --packagePath PATH_TO_WIN32X64_VSIX
```

#### Continuous integration

Managing multiple platform-specific VSIXs might get overwhelming, so we suggest automating your extension's build process with [continuous integration](by-subject/vscode-docs/api/vscode-docs-api-working-with-extensions-continuous-integration.md) (CI) tooling. For example, you can use [GitHub Actions](https://github.com/features/actions) to build your extensions. Our [platform-specific extension sample](https://github.com/microsoft/vscode-platform-specific-sample) can be used as a starting point for learning: its [workflow](https://github.com/microsoft/vscode-platform-specific-sample/blob/main/.github/workflows/ci.yml) enables the common scenario of using platform-specific extension support to distribute native node modules as dependencies across all supported VS Code targets.
