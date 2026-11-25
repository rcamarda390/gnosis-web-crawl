---
title: "VS Code API: <a name=\"WorkspaceEdit\"></a><span class=\"code-item\" id=976>WorkspaceEdit</span> (cont. 3)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"WorkspaceEdit\"></a><span class=\"code-item\" id=976>WorkspaceEdit</span> (cont. 3)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-715.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-717.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="WorkspaceEdit"></a><span class="code-item" id=976>WorkspaceEdit</span> (cont. 3).

## <a name="WorkspaceEdit"></a><span class="code-item" id=976>WorkspaceEdit</span> (cont. 3)

<a name="WorkspaceEdit.delete"></a><span class="ts" id=993 data-target="#details-993" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">delete</span><span>(</span><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a>, <span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a>, <span class="ident">metadata</span><span>?</span><span>: </span><a class="type-ref" href="#WorkspaceEditEntryMetadata">WorkspaceEditEntryMetadata</a><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-993">
<div class="comment"><p>Delete the text at the given range.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>A resource identifier.</p>
</div></td></tr>
<tr><td><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a></td><td><div class="comment"><p>A range.</p>
</div></td></tr>
<tr><td><span class="ident">metadata</span><span>?</span><span>: </span><a class="type-ref" href="#WorkspaceEditEntryMetadata">WorkspaceEditEntryMetadata</a></td><td><div class="comment"><p>Optional metadata for the entry.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="WorkspaceEdit"></a><span class="code-item" id=976>WorkspaceEdit</span> (cont. 4)

<a name="WorkspaceEdit.deleteFile"></a><span class="ts" id=1026 data-target="#details-1026" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">deleteFile</span><span>(</span><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a>, <span class="ident">options</span><span>?</span><span>: </span>{ignoreIfNotExists: <span class="type-intrinsic">boolean</span>, recursive: <span class="type-intrinsic">boolean</span>}, <span class="ident">metadata</span><span>?</span><span>: </span><a class="type-ref" href="#WorkspaceEditEntryMetadata">WorkspaceEditEntryMetadata</a><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-1026">
<div class="comment"><p>Delete a file or folder.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>The uri of the file that is to be deleted.</p>
</div></td></tr>
<tr><td><span class="ident">options</span><span>?</span><span>: </span>{ignoreIfNotExists: <span class="type-intrinsic">boolean</span>, recursive: <span class="type-intrinsic">boolean</span>}</td><td><div class="comment"></div></td></tr>
<tr><td><span class="ident">metadata</span><span>?</span><span>: </span><a class="type-ref" href="#WorkspaceEditEntryMetadata">WorkspaceEditEntryMetadata</a></td><td><div class="comment"><p>Optional metadata for the entry.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
