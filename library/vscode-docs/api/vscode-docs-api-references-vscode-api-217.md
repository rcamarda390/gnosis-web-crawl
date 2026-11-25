---
title: "VS Code API: <a name=\"DataTransferItem\"></a><span class=\"code-item\" id=2917>DataTransferItem</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"DataTransferItem\"></a><span class=\"code-item\" id=2917>DataTransferItem</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-216.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-218.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DataTransferItem"></a><span class="code-item" id=2917>DataTransferItem</span> (cont. 1).

## <a name="DataTransferItem"></a><span class="code-item" id=2917>DataTransferItem</span> (cont. 1)

<a name="DataTransferItem.asFile"></a><span class="ts" id=2924 data-target="#details-2924" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">asFile</span><span>(</span><span>)</span><span>: </span><a class="type-ref" href="#DataTransferFile">DataTransferFile</a></span>
<div class="details collapse" id="details-2924">
<div class="comment"><p>Try getting the <a href="#DataTransferFile">file</a> associated with this data transfer item.</p>
<p>Note that the file object is only valid for the scope of the drag and drop operation.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#DataTransferFile">DataTransferFile</a></td><td><div class="comment"><p>The file for the data transfer or <code>undefined</code> if the item is either not a file or the
file data cannot be accessed.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="DataTransferItem"></a><span class="code-item" id=2917>DataTransferItem</span> (cont. 2)

<a name="DataTransferItem.asString"></a><span class="ts" id=2922 data-target="#details-2922" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">asString</span><span>(</span><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">string</span>&gt;</span>
<div class="details collapse" id="details-2922">
<div class="comment"><p>Get a string representation of this item.</p>
<p>If <a href="#DataTransferItem.value">DataTransferItem.value</a> is an object, this returns the result of json stringifying <a href="#DataTransferItem.value">DataTransferItem.value</a> value.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">string</span>&gt;</td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="DebugAdapter"></a><span class="code-item" id=4132>DebugAdapter</span>

<div class="comment"><p>A debug adapter that implements the Debug Adapter Protocol can be registered with the editor if it implements the DebugAdapter interface.</p>
</div>

#### Events

<a name="DebugAdapter.onDidSendMessage"></a><span class="ts" id=4133 data-target="#details-4133" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidSendMessage</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#DebugProtocolMessage">DebugProtocolMessage</a>&gt;</span>
<div class="details collapse" id="details-4133">
<div class="comment"><p>An event which fires after the debug adapter has sent a Debug Adapter Protocol message to the editor.
Messages can be requests, responses, or events.</p>
</div>
</div>

#### Methods

<a name="DebugAdapter.dispose"></a><span class="ts" id=4138 data-target="#details-4138" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">dispose</span><span>(</span><span>)</span><span>: </span><span class="type-intrinsic">any</span></span>
<div class="details collapse" id="details-4138">
<div class="comment"><p>Dispose this object.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">any</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
