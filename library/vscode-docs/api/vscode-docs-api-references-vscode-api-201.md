---
title: "VS Code API: <a name=\"CustomDocumentBackupContext\"></a><span class=\"code-item\" id=2518>CustomDocumentBackupContext</span"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"CustomDocumentBackupContext\"></a><span class=\"code-item\" id=2518>CustomDocumentBackupContext</span."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-200.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-202.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="CustomDocumentBackupContext"></a><span class="code-item" id=2518>CustomDocumentBackupContext</span.

## <a name="CustomDocumentBackupContext"></a><span class="code-item" id=2518>CustomDocumentBackupContext</span>

<div class="comment"><p>Additional information used to implement <a href="#CustomDocumentBackup">CustomDocumentBackup</a>.</p>
</div>

#### Properties

<a name="CustomDocumentBackupContext.destination"></a><span class="ts" id=2519 data-target="#details-2519" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">destination</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></span>
<div class="details collapse" id="details-2519">
<div class="comment"><p>Suggested file location to write the new backup.</p>
<p>Note that your extension is free to ignore this and use its own strategy for backup.</p>
<p>If the editor is for a resource from the current workspace, <code>destination</code> will point to a file inside
<code>ExtensionContext.storagePath</code>. The parent folder of <code>destination</code> may not exist, so make sure to created it
before writing the backup to this location.</p>
</div>
</div>

## <a name="CustomDocumentContentChangeEvent"></a><span class="code-item" id=2511>CustomDocumentContentChangeEvent&lt;T&gt;</span>

<div class="comment"><p>Event triggered by extensions to signal to the editor that the content of a <a href="#CustomDocument">CustomDocument</a>
has changed.</p>
<p><em>See also</em>
<a href="#CustomEditorProvider.onDidChangeCustomDocument">CustomEditorProvider.onDidChangeCustomDocument</a>.</p>
</div>

#### Properties

<a name="CustomDocumentContentChangeEvent.document"></a><span class="ts" id=2513 data-target="#details-2513" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">document</span><span>: </span><span class="type-ref">T</span></span>
<div class="details collapse" id="details-2513">
<div class="comment"><p>The document that the change is for.</p>
</div>
</div>

## <a name="CustomDocumentEditEvent"></a><span class="code-item" id=2503>CustomDocumentEditEvent&lt;T&gt;</span>

<div class="comment"><p>Event triggered by extensions to signal to the editor that an edit has occurred on an <a href="#CustomDocument">CustomDocument</a>.</p>
<p><em>See also</em>
<a href="#CustomEditorProvider.onDidChangeCustomDocument">CustomEditorProvider.onDidChangeCustomDocument</a>.</p>
</div>

#### Properties

<a name="CustomDocumentEditEvent.document"></a><span class="ts" id=2505 data-target="#details-2505" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">document</span><span>: </span><span class="type-ref">T</span></span>
<div class="details collapse" id="details-2505">
<div class="comment"><p>The document that the edit is for.</p>
</div>
</div>

<a name="CustomDocumentEditEvent.label"></a><span class="ts" id=2510 data-target="#details-2510" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">label</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-2510">
<div class="comment"><p>Display name describing the edit.</p>
<p>This will be shown to users in the UI for undo/redo operations.</p>
</div>
</div>

#### Methods
