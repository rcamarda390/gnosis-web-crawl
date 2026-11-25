---
title: "VS Code API: <a name=\"WorkspaceEdit\"></a><span class=\"code-item\" id=976>WorkspaceEdit</span> (cont. 14)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"WorkspaceEdit\"></a><span class=\"code-item\" id=976>WorkspaceEdit</span> (cont. 14)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-720.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-722.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="WorkspaceEdit"></a><span class="code-item" id=976>WorkspaceEdit</span> (cont. 14).

## <a name="WorkspaceEdit"></a><span class="code-item" id=976>WorkspaceEdit</span> (cont. 14)

<a name="WorkspaceEdit.set"></a><span class="ts" id=1010 data-target="#details-1010" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">set</span><span>(</span><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a>, <span class="ident">edits</span><span>: </span>ReadonlyArray&lt;[<a class="type-ref" href="#NotebookEdit">NotebookEdit</a>, <a class="type-ref" href="#WorkspaceEditEntryMetadata">WorkspaceEditEntryMetadata</a>]&gt;<span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-1010">
<div class="comment"><p>Set (and replace) notebook edits with metadata for a resource.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>A resource identifier.</p>
</div></td></tr>
<tr><td><span class="ident">edits</span><span>: </span>ReadonlyArray&lt;[<a class="type-ref" href="#NotebookEdit">NotebookEdit</a>, <a class="type-ref" href="#WorkspaceEditEntryMetadata">WorkspaceEditEntryMetadata</a>]&gt;</td><td><div class="comment"><p>An array of edits.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="WorkspaceEditEntryMetadata"></a><span class="code-item" id=969>WorkspaceEditEntryMetadata</span>

<div class="comment"><p>Additional data for entries of a workspace edit. Supports to label entries and marks entries
as needing confirmation by the user. The editor groups edits with equal labels into tree nodes,
for instance all edits labelled with &quot;Changes in Strings&quot; would be a tree node.</p>
</div>

#### Properties

<a name="WorkspaceEditEntryMetadata.description"></a><span class="ts" id=972 data-target="#details-972" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">description</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-972">
<div class="comment"><p>A human-readable string which is rendered less prominent on the same line.</p>
</div>
</div>

<a name="WorkspaceEditEntryMetadata.iconPath"></a><span class="ts" id=973 data-target="#details-973" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">iconPath</span><span>?</span><span>: </span><a class="type-ref" href="#IconPath">IconPath</a></span>
<div class="details collapse" id="details-973">
<div class="comment"><p>The icon path or <a href="#ThemeIcon">ThemeIcon</a> for the edit.</p>
</div>
</div>

<a name="WorkspaceEditEntryMetadata.label"></a><span class="ts" id=971 data-target="#details-971" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-971">
<div class="comment"><p>A human-readable string which is rendered prominent.</p>
</div>
</div>

## <a name="WorkspaceEditEntryMetadata"></a><span class="code-item" id=969>WorkspaceEditEntryMetadata</span> (cont. 1)

<a name="WorkspaceEditEntryMetadata.needsConfirmation"></a><span class="ts" id=970 data-target="#details-970" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">needsConfirmation</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-970">
<div class="comment"><p>A flag which indicates that user confirmation is needed.</p>
</div>
</div>
