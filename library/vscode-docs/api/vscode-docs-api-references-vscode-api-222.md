---
title: "VS Code API: <a name=\"DebugAdapterServer\"></a><span class=\"code-item\" id=4120>DebugAdapterServer</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"DebugAdapterServer\"></a><span class=\"code-item\" id=4120>DebugAdapterServer</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-221.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-223.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DebugAdapterServer"></a><span class="code-item" id=4120>DebugAdapterServer</span>.

## <a name="DebugAdapterServer"></a><span class="code-item" id=4120>DebugAdapterServer</span>

<div class="comment"><p>Represents a debug adapter running as a socket based server.</p>
</div>

#### Constructors

<a name="DebugAdapterServer.DebugAdapterServer"></a><span class="ts" id=4122 data-target="#details-4122" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">DebugAdapterServer</span><span>(</span><span class="ident">port</span><span>: </span><span class="type-intrinsic">number</span>, <span class="ident">host</span><span>?</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#DebugAdapterServer">DebugAdapterServer</a></span>
<div class="details collapse" id="details-4122">
<div class="comment"><p>Create a description for a debug adapter running as a socket based server.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">port</span><span>: </span><span class="type-intrinsic">number</span></td><td><div class="comment"></div></td></tr>
<tr><td><span class="ident">host</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"></div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#DebugAdapterServer">DebugAdapterServer</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="DebugAdapterServer.host"></a><span class="ts" id=4126 data-target="#details-4126" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">host</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4126">
<div class="comment"><p>The host.</p>
</div>
</div>

## <a name="DebugAdapterServer"></a><span class="code-item" id=4120>DebugAdapterServer</span> (cont. 1)

<a name="DebugAdapterServer.port"></a><span class="ts" id=4125 data-target="#details-4125" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">port</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-4125">
<div class="comment"><p>The port.</p>
</div>
</div>

## <a name="DebugAdapterTracker"></a><span class="code-item" id=4149>DebugAdapterTracker</span>

<div class="comment"><p>A Debug Adapter Tracker is a means to track the communication between the editor and a Debug Adapter.</p>
</div>

#### Events

<a name="DebugAdapterTracker.onDidSendMessage"></a><span class="ts" id=4156 data-target="#details-4156" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidSendMessage</span><span>(</span><span class="ident">message</span><span>: </span><span class="type-intrinsic">any</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-4156">
<div class="comment"><p>The debug adapter has sent a Debug Adapter Protocol message to the editor.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">message</span><span>: </span><span class="type-intrinsic">any</span></td><td><div class="comment"></div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
