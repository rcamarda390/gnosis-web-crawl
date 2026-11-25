---
title: "VS Code API: <a name=\"DataTransferFile\"></a><span class=\"code-item\" id=2912>DataTransferFile</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"DataTransferFile\"></a><span class=\"code-item\" id=2912>DataTransferFile</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-215.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-217.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DataTransferFile"></a><span class="code-item" id=2912>DataTransferFile</span>.

## <a name="DataTransferFile"></a><span class="code-item" id=2912>DataTransferFile</span>

<div class="comment"><p>A file associated with a <a href="#DataTransferItem">DataTransferItem</a>.</p>
<p>Instances of this type can only be created by the editor and not by extensions.</p>
</div>

#### Properties

<a name="DataTransferFile.name"></a><span class="ts" id=2913 data-target="#details-2913" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-2913">
<div class="comment"><p>The name of the file.</p>
</div>
</div>

<a name="DataTransferFile.uri"></a><span class="ts" id=2914 data-target="#details-2914" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">uri</span><span>?</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></span>
<div class="details collapse" id="details-2914">
<div class="comment"><p>The full file path of the file.</p>
<p>May be <code>undefined</code> on web.</p>
</div>
</div>

#### Methods

<a name="DataTransferFile.data"></a><span class="ts" id=2916 data-target="#details-2916" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">data</span><span>(</span><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-ref-ts">Uint8Array</span>&lt;<span class="type-ref-ts">ArrayBufferLike</span>&gt;&gt;</span>
<div class="details collapse" id="details-2916">
<div class="comment"><p>The full file contents of the file.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-ref-ts">Uint8Array</span>&lt;<span class="type-ref-ts">ArrayBufferLike</span>&gt;&gt;</td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="DataTransferItem"></a><span class="code-item" id=2917>DataTransferItem</span>

<div class="comment"><p>Encapsulates data transferred during drag and drop operations.</p>
</div>

#### Constructors

<a name="DataTransferItem.DataTransferItem"></a><span class="ts" id=2919 data-target="#details-2919" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">DataTransferItem</span><span>(</span><span class="ident">value</span><span>: </span><span class="type-intrinsic">any</span><span>)</span><span>: </span><a class="type-ref" href="#DataTransferItem">DataTransferItem</a></span>
<div class="details collapse" id="details-2919">
<div class="comment"></div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">value</span><span>: </span><span class="type-intrinsic">any</span></td><td><div class="comment"><p>Custom data stored on this item. Can be retrieved using <a href="#DataTransferItem.value">DataTransferItem.value</a>.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#DataTransferItem">DataTransferItem</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="DataTransferItem.value"></a><span class="ts" id=2925 data-target="#details-2925" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">value</span><span>: </span><span class="type-intrinsic">any</span></span>
<div class="details collapse" id="details-2925">
<div class="comment"><p>Custom data stored on this item.</p>
<p>You can use <code>value</code> to share data across operations. The original object can be retrieved so long as the extension that
created the <code>DataTransferItem</code> runs in the same extension host.</p>
</div>
</div>

#### Methods
