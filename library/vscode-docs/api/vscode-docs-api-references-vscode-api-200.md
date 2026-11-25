---
title: "VS Code API: <a name=\"CustomDocument\"></a><span class=\"code-item\" id=2499>CustomDocument</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"CustomDocument\"></a><span class=\"code-item\" id=2499>CustomDocument</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-199.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-201.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="CustomDocument"></a><span class="code-item" id=2499>CustomDocument</span>.

## <a name="CustomDocument"></a><span class="code-item" id=2499>CustomDocument</span>

<div class="comment"><p>Represents a custom document used by a <a href="#CustomEditorProvider">CustomEditorProvider</a>.</p>
<p>Custom documents are only used within a given <code>CustomEditorProvider</code>. The lifecycle of a <code>CustomDocument</code> is
managed by the editor. When no more references remain to a <code>CustomDocument</code>, it is disposed of.</p>
</div>

#### Properties

<a name="CustomDocument.uri"></a><span class="ts" id=2500 data-target="#details-2500" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></span>
<div class="details collapse" id="details-2500">
<div class="comment"><p>The associated uri for this document.</p>
</div>
</div>

#### Methods

<a name="CustomDocument.dispose"></a><span class="ts" id=2502 data-target="#details-2502" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">dispose</span><span>(</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-2502">
<div class="comment"><p>Dispose of the custom document.</p>
<p>This is invoked by the editor when there are no more references to a given <code>CustomDocument</code> (for example when
all editors associated with the document have been closed.)</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="CustomDocumentBackup"></a><span class="code-item" id=2514>CustomDocumentBackup</span>

<div class="comment"><p>A backup for an <a href="#CustomDocument">CustomDocument</a>.</p>
</div>

#### Properties

<a name="CustomDocumentBackup.id"></a><span class="ts" id=2515 data-target="#details-2515" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-2515">
<div class="comment"><p>Unique identifier for the backup.</p>
<p>This id is passed back to your extension in <a href="#CustomReadonlyEditorProvider.openCustomDocument">openCustomDocument</a> when opening a custom editor from a backup.</p>
</div>
</div>

#### Methods

<a name="CustomDocumentBackup.delete"></a><span class="ts" id=2517 data-target="#details-2517" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">delete</span><span>(</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-2517">
<div class="comment"><p>Delete the current backup.</p>
<p>This is called by the editor when it is clear the current backup is no longer needed, such as when a new backup
is made or when the file is saved.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
