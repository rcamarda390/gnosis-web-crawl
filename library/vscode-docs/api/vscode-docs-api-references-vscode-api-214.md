---
title: "VS Code API: <a name=\"DataTransfer\"></a><span class=\"code-item\" id=2926>DataTransfer</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"DataTransfer\"></a><span class=\"code-item\" id=2926>DataTransfer</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-213.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-215.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DataTransfer"></a><span class="code-item" id=2926>DataTransfer</span> (cont. 1).

## <a name="DataTransfer"></a><span class="code-item" id=2926>DataTransfer</span> (cont. 1)

<a name="DataTransfer.[iterator]"></a><span class="ts" id=2946 data-target="#details-2946" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">[iterator]</span><span>(</span><span>)</span><span>: </span><span class="type-ref-ts">IterableIterator</span>&lt;[mimeType: <span class="type-intrinsic">string</span>, item: <a class="type-ref" href="#DataTransferItem">DataTransferItem</a>]&gt;</span>
<div class="details collapse" id="details-2946">
<div class="comment"><p>Get a new iterator with the <code>[mime, item]</code> pairs for each element in this data transfer.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref-ts">IterableIterator</span>&lt;[mimeType: <span class="type-intrinsic">string</span>, item: <a class="type-ref" href="#DataTransferItem">DataTransferItem</a>]&gt;</td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="DataTransfer"></a><span class="code-item" id=2926>DataTransfer</span> (cont. 2)

<a name="DataTransfer.forEach"></a><span class="ts" id=2937 data-target="#details-2937" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">forEach</span><span>(</span><span class="ident">callbackfn</span><span>: </span>(item: <a class="type-ref" href="#DataTransferItem">DataTransferItem</a>, mimeType: <span class="type-intrinsic">string</span>, dataTransfer: <a class="type-ref" href="#DataTransfer">DataTransfer</a>) =&gt; <span class="type-intrinsic">void</span>, <span class="ident">thisArg</span><span>?</span><span>: </span><span class="type-intrinsic">any</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-2937">
<div class="comment"><p>Allows iteration through the data transfer items.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">callbackfn</span><span>: </span>(item: <a class="type-ref" href="#DataTransferItem">DataTransferItem</a>, mimeType: <span class="type-intrinsic">string</span>, dataTransfer: <a class="type-ref" href="#DataTransfer">DataTransfer</a>) =&gt; <span class="type-intrinsic">void</span></td><td><div class="comment"><p>Callback for iteration through the data transfer items.</p>
</div></td></tr>
<tr><td><span class="ident">thisArg</span><span>?</span><span>: </span><span class="type-intrinsic">any</span></td><td><div class="comment"><p>The <code>this</code> context used when invoking the handler function.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
