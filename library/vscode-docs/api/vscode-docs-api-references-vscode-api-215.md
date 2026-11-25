---
title: "VS Code API: <a name=\"DataTransfer\"></a><span class=\"code-item\" id=2926>DataTransfer</span> (cont. 3)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"DataTransfer\"></a><span class=\"code-item\" id=2926>DataTransfer</span> (cont. 3)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-214.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-216.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DataTransfer"></a><span class="code-item" id=2926>DataTransfer</span> (cont. 3).

## <a name="DataTransfer"></a><span class="code-item" id=2926>DataTransfer</span> (cont. 3)

<a name="DataTransfer.get"></a><span class="ts" id=2930 data-target="#details-2930" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">get</span><span>(</span><span class="ident">mimeType</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#DataTransferItem">DataTransferItem</a></span>
<div class="details collapse" id="details-2930">
<div class="comment"><p>Retrieves the data transfer item for a given mime type.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">mimeType</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The mime type to get the data transfer item for, such as <code>text/plain</code> or <code>image/png</code>.
Mimes type look ups are case-insensitive.</p>
<p>Special mime types:</p>
<ul>
<li><code>text/uri-list</code> — A string with <code>toString()</code>ed Uris separated by <code>\r\n</code>. To specify a cursor position in the file,
set the Uri&#39;s fragment to <code>L3,5</code>, where 3 is the line number and 5 is the column number.</li>
</ul>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#DataTransferItem">DataTransferItem</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="DataTransfer"></a><span class="code-item" id=2926>DataTransfer</span> (cont. 4)

<a name="DataTransfer.set"></a><span class="ts" id=2933 data-target="#details-2933" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">set</span><span>(</span><span class="ident">mimeType</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">value</span><span>: </span><a class="type-ref" href="#DataTransferItem">DataTransferItem</a><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-2933">
<div class="comment"><p>Sets a mime type to data transfer item mapping.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">mimeType</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The mime type to set the data for. Mimes types stored in lower case, with case-insensitive looks up.</p>
</div></td></tr>
<tr><td><span class="ident">value</span><span>: </span><a class="type-ref" href="#DataTransferItem">DataTransferItem</a></td><td><div class="comment"><p>The data transfer item for the given mime type.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
