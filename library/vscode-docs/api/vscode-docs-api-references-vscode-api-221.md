---
title: "VS Code API: <a name=\"DebugAdapterInlineImplementation\"></a><span class=\"code-item\" id=4139>DebugAdapterInlineImplementa"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"DebugAdapterInlineImplementation\"></a><span class=\"code-item\" id=4139>DebugAdapterInlineImplementa."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-220.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-222.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DebugAdapterInlineImplementation"></a><span class="code-item" id=4139>DebugAdapterInlineImplementa.

## <a name="DebugAdapterInlineImplementation"></a><span class="code-item" id=4139>DebugAdapterInlineImplementation</span>

<div class="comment"><p>A debug adapter descriptor for an inline implementation.</p>
</div>

#### Constructors

<a name="DebugAdapterInlineImplementation.DebugAdapterInlineImplementation"></a><span class="ts" id=4141 data-target="#details-4141" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">DebugAdapterInlineImplementation</span><span>(</span><span class="ident">implementation</span><span>: </span><a class="type-ref" href="#DebugAdapter">DebugAdapter</a><span>)</span><span>: </span><a class="type-ref" href="#DebugAdapterInlineImplementation">DebugAdapterInlineImplementation</a></span>
<div class="details collapse" id="details-4141">
<div class="comment"><p>Create a descriptor for an inline implementation of a debug adapter.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">implementation</span><span>: </span><a class="type-ref" href="#DebugAdapter">DebugAdapter</a></td><td><div class="comment"></div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#DebugAdapterInlineImplementation">DebugAdapterInlineImplementation</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="DebugAdapterNamedPipeServer"></a><span class="code-item" id=4127>DebugAdapterNamedPipeServer</span>

<div class="comment"><p>Represents a debug adapter running as a Named Pipe (on Windows)/UNIX Domain Socket (on non-Windows) based server.</p>
</div>

#### Constructors

<a name="DebugAdapterNamedPipeServer.DebugAdapterNamedPipeServer"></a><span class="ts" id=4129 data-target="#details-4129" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">DebugAdapterNamedPipeServer</span><span>(</span><span class="ident">path</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#DebugAdapterNamedPipeServer">DebugAdapterNamedPipeServer</a></span>
<div class="details collapse" id="details-4129">
<div class="comment"><p>Create a description for a debug adapter running as a Named Pipe (on Windows)/UNIX Domain Socket (on non-Windows) based server.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">path</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"></div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#DebugAdapterNamedPipeServer">DebugAdapterNamedPipeServer</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="DebugAdapterNamedPipeServer.path"></a><span class="ts" id=4131 data-target="#details-4131" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">path</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4131">
<div class="comment"><p>The path to the NamedPipe/UNIX Domain Socket.</p>
</div>
</div>
