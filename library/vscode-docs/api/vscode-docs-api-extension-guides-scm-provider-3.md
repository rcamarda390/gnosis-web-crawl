---
title: "Source Control API: SCM Input Box"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/scm-provider.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Source Control API: SCM Input Box."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-scm-provider.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-scm-provider-2.md
---

# Source Control API

> Source: https://code.visualstudio.com/api/extension-guides/scm-provider.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Source Control API: SCM Input Box.

## SCM Input Box

The Source Control Input Box, located atop of each Source Control view, allows the user to input a message. You can get (and set) this message in order to perform operations. In Git, for example, this is used as the commit box, in which users type in commit messages and git commit commands pick them up.

```ts
export interface SourceControlInputBox {
  value: string;
}

export interface SourceControl {
  readonly inputBox: SourceControlInputBox;
}
```

The user can type <kbd>Ctrl+Enter</kbd> (or <kbd>Cmd+Enter</kbd> on macOS) to accept any message. You can handle this event by providing a acceptInputCommand to your SourceControl instance.

```ts
export interface SourceControl {
  readonly acceptInputCommand?: Command;
}
```

## Quick Diff

VS Code also supports displaying quick diff editor gutter decorations. Clicking those decorations will reveal an inline diff experience, to which you can contribute contextual commands:

SCM quick diff

These decorations are computed by VS Code itself. All you need to do is provide VS Code with the original contents of any given file.

```ts
export interface SourceControl {
  quickDiffProvider?: QuickDiffProvider;
}
```

Using a QuickDiffProvider's provideOriginalResource method, your implementation is able to tell VS Code the Uri of the original resource that matches the resource whose Uri is provided as an argument to the method.

Combine this API with the [registerTextDocumentContentProvider method in the workspace namespace](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md), which lets you provide contents for arbitrary resources, given a [Uri](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md) matching the custom scheme that it registered for.

## Next steps

To learn more about VS Code extensibility model, try these topics:

- [SCM API Reference](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md) - Read the full SCM API documentation
- [Git Extension](https://github.com/microsoft/vscode/tree/main/extensions/git) - Learn by reading the Git extension implementation
- [Extension API Overview](https://code.visualstudio.com/api) - Learn about the full VS Code extensibility model.
- [Extension Manifest File](by-subject/vscode-docs/api/vscode-docs-api-references-extension-manifest.md) - VS Code package.json extension manifest file reference
- [Contribution Points](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md) - VS Code contribution points reference
