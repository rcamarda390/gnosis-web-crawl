---
title: "VS Code API: <a name=\"WorkspaceEdit\"></a><span class=\"code-item\" id=976>WorkspaceEdit</span> (cont. 9)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"WorkspaceEdit\"></a><span class=\"code-item\" id=976>WorkspaceEdit</span> (cont. 9)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-718.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-720.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="WorkspaceEdit"></a><span class="code-item" id=976>WorkspaceEdit</span> (cont. 9).

## <a name="WorkspaceEdit"></a><span class="code-item" id=976>WorkspaceEdit</span> (cont. 9)

<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="WorkspaceEdit"></a><span class="code-item" id=976>WorkspaceEdit</span> (cont. 10)

<a name="WorkspaceEdit.replace"></a><span class="ts" id=981 data-target="#details-981" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">replace</span><span>(</span><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a>, <span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a>, <span class="ident">newText</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">metadata</span><span>?</span><span>: </span><a class="type-ref" href="#WorkspaceEditEntryMetadata">WorkspaceEditEntryMetadata</a><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-981">
<div class="comment"><p>Replace the given range with given text for the given resource.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>A resource identifier.</p>
</div></td></tr>
<tr><td><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a></td><td><div class="comment"><p>A range.</p>
</div></td></tr>
<tr><td><span class="ident">newText</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>A string.</p>
</div></td></tr>
<tr><td><span class="ident">metadata</span><span>?</span><span>: </span><a class="type-ref" href="#WorkspaceEditEntryMetadata">WorkspaceEditEntryMetadata</a></td><td><div class="comment"><p>Optional metadata for the entry.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="WorkspaceEdit"></a><span class="code-item" id=976>WorkspaceEdit</span> (cont. 11)

<a name="WorkspaceEdit.set"></a><span class="ts" id=1001 data-target="#details-1001" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">set</span><span>(</span><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a>, <span class="ident">edits</span><span>: </span>ReadonlyArray&lt;<a class="type-ref" href="#TextEdit">TextEdit</a> &#124; <a class="type-ref" href="#SnippetTextEdit">SnippetTextEdit</a>&gt;<span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-1001">
<div class="comment"><p>Set (and replace) text edits or snippet edits for a resource.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>A resource identifier.</p>
</div></td></tr>
<tr><td><span class="ident">edits</span><span>: </span>ReadonlyArray&lt;<a class="type-ref" href="#TextEdit">TextEdit</a> &#124; <a class="type-ref" href="#SnippetTextEdit">SnippetTextEdit</a>&gt;</td><td><div class="comment"><p>An array of edits.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
