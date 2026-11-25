---
title: "VS Code API: <a name=\"WorkspaceEdit\"></a><span class=\"code-item\" id=976>WorkspaceEdit</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"WorkspaceEdit\"></a><span class=\"code-item\" id=976>WorkspaceEdit</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-714.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-716.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="WorkspaceEdit"></a><span class="code-item" id=976>WorkspaceEdit</span> (cont. 1).

## <a name="WorkspaceEdit"></a><span class="code-item" id=976>WorkspaceEdit</span> (cont. 1)

<a name="WorkspaceEdit.createFile"></a><span class="ts" id=1017 data-target="#details-1017" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">createFile</span><span>(</span><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a>, <span class="ident">options</span><span>?</span><span>: </span>{contents: <span class="type-ref-ts">Uint8Array</span>&lt;<span class="type-ref-ts">ArrayBufferLike</span>&gt; &#124; <a class="type-ref" href="#DataTransferFile">DataTransferFile</a>, ignoreIfExists: <span class="type-intrinsic">boolean</span>, overwrite: <span class="type-intrinsic">boolean</span>}, <span class="ident">metadata</span><span>?</span><span>: </span><a class="type-ref" href="#WorkspaceEditEntryMetadata">WorkspaceEditEntryMetadata</a><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-1017">
<div class="comment"><p>Create a regular file.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>Uri of the new file.</p>
</div></td></tr>
<tr><td><span class="ident">options</span><span>?</span><span>: </span>{contents: <span class="type-ref-ts">Uint8Array</span>&lt;<span class="type-ref-ts">ArrayBufferLike</span>&gt; &#124; <a class="type-ref" href="#DataTransferFile">DataTransferFile</a>, ignoreIfExists: <span class="type-intrinsic">boolean</span>, overwrite: <span class="type-intrinsic">boolean</span>}</td><td><div class="comment"><p>Defines if an existing file should be overwritten or be
ignored. When <code>overwrite</code> and <code>ignoreIfExists</code> are both set <code>overwrite</code> wins.
When both are unset and when the file already exists then the edit cannot

## <a name="WorkspaceEdit"></a><span class="code-item" id=976>WorkspaceEdit</span> (cont. 2)

be applied successfully. The <code>content</code>-property allows to set the initial contents
the file is being created with.</p>
</div></td></tr>
<tr><td><span class="ident">metadata</span><span>?</span><span>: </span><a class="type-ref" href="#WorkspaceEditEntryMetadata">WorkspaceEditEntryMetadata</a></td><td><div class="comment"><p>Optional metadata for the entry.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
