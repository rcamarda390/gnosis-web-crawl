---
title: "VS Code API: workspace (cont. 12)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: workspace (cont. 12)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-103.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-105.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: workspace (cont. 12).

## workspace (cont. 12)

<a name="workspace.onDidSaveTextDocument"></a><span class="ts" id=3523 data-target="#details-3523" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidSaveTextDocument</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#TextDocument">TextDocument</a>&gt;</span>
<div class="details collapse" id="details-3523">
<div class="comment"><p>An event that is emitted when a <a href="#TextDocument">text document</a> is saved to disk.</p>
</div>
</div>

<a name="workspace.onWillCreateFiles"></a><span class="ts" id=3530 data-target="#details-3530" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onWillCreateFiles</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#FileWillCreateEvent">FileWillCreateEvent</a>&gt;</span>
<div class="details collapse" id="details-3530">
<div class="comment"><p>An event that is emitted when files are being created.</p>
<p><em>Note 1:</em> This event is triggered by user gestures, like creating a file from the
explorer, or from the <a href="#workspace.applyEdit">workspace.applyEdit</a>-api. This event is <em>not</em> fired when
files change on disk, e.g triggered by another application, or when using the
<a href="#FileSystem">workspace.fs</a>-api.</p>
<p><em>Note 2:</em> When this event is fired, edits to files that are are being created cannot be applied.</p>
</div>
</div>

## workspace (cont. 13)

<a name="workspace.onWillDeleteFiles"></a><span class="ts" id=3532 data-target="#details-3532" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onWillDeleteFiles</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#FileWillDeleteEvent">FileWillDeleteEvent</a>&gt;</span>
<div class="details collapse" id="details-3532">
<div class="comment"><p>An event that is emitted when files are being deleted.</p>
<p><em>Note 1:</em> This event is triggered by user gestures, like deleting a file from the
explorer, or from the <a href="#workspace.applyEdit">workspace.applyEdit</a>-api, but this event is <em>not</em> fired when
files change on disk, e.g triggered by another application, or when using the
<a href="#FileSystem">workspace.fs</a>-api.</p>
<p><em>Note 2:</em> When deleting a folder with children only one event is fired.</p>
</div>
</div>

<a name="workspace.onWillRenameFiles"></a><span class="ts" id=3534 data-target="#details-3534" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onWillRenameFiles</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#FileWillRenameEvent">FileWillRenameEvent</a>&gt;</span>
<div class="details collapse" id="details-3534">
<div class="comment"><p>An event that is emitted when files are being renamed.</p>
<p><em>Note 1:</em> This event is triggered by user gestures, like renaming a file from the
explorer, and from the <a href="#workspace.applyEdit">workspace.applyEdit</a>-api, but this event is <em>not</em> fired when
files change on disk, e.g triggered by another application, or when using the
<a href="#FileSystem">workspace.fs</a>-api.</p>
<p><em>Note 2:</em> When renaming a folder with children only one event is fired.</p>
</div>
</div>
