---
title: "VS Code API: workspace (cont. 16)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: workspace (cont. 16)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-105.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-107.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: workspace (cont. 16).

## workspace (cont. 16)

<a name="workspace.applyEdit"></a><span class="ts" id=3424 data-target="#details-3424" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">applyEdit</span><span>(</span><span class="ident">edit</span><span>: </span><a class="type-ref" href="#WorkspaceEdit">WorkspaceEdit</a>, <span class="ident">metadata</span><span>?</span><span>: </span><a class="type-ref" href="#WorkspaceEditMetadata">WorkspaceEditMetadata</a><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">boolean</span>&gt;</span>
<div class="details collapse" id="details-3424">
<div class="comment"><p>Make changes to one or many resources or create, delete, and rename resources as defined by the given
<a href="#WorkspaceEdit">workspace edit</a>.</p>
<p>All changes of a workspace edit are applied in the same order in which they have been added. If
multiple textual inserts are made at the same position, these strings appear in the resulting text
in the order the &#39;inserts&#39; were made, unless that are interleaved with resource edits. Invalid sequences
like &#39;delete file a&#39; -&gt; &#39;insert text in file a&#39; cause failure of the operation.</p>
<p>When applying a workspace edit that consists only of text edits an &#39;all-or-nothing&#39;-strategy is used.
A workspace edit with resource creations or deletions aborts the operation, e.g. consecutive edits will
not be attempted, when a single edit fails.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">edit</span><span>: </span><a class="type-ref" href="#WorkspaceEdit">WorkspaceEdit</a></td><td><div class="comment"><p>A workspace edit.</p>
</div></td></tr>

## workspace (cont. 17)

<tr><td><span class="ident">metadata</span><span>?</span><span>: </span><a class="type-ref" href="#WorkspaceEditMetadata">WorkspaceEditMetadata</a></td><td><div class="comment"><p>Optional <a href="#WorkspaceEditMetadata">metadata</a> for the edit.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">boolean</span>&gt;</td><td><div class="comment"><p>A thenable that resolves when the edit could be applied.</p>
</div></td></tr>
</table>
</div>
</div>
