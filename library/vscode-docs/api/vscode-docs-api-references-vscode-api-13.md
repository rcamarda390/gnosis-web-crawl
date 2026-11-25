---
title: "VS Code API: debug (cont. 5)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: debug (cont. 5)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-12.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-14.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: debug (cont. 5).

## debug (cont. 5)

<a name="debug.asDebugSourceUri"></a><span class="ts" id=4284 data-target="#details-4284" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">asDebugSourceUri</span><span>(</span><span class="ident">source</span><span>: </span><a class="type-ref" href="#DebugProtocolSource">DebugProtocolSource</a>, <span class="ident">session</span><span>?</span><span>: </span><a class="type-ref" href="#DebugSession">DebugSession</a><span>)</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></span>
<div class="details collapse" id="details-4284">
<div class="comment"><p>Converts a &quot;Source&quot; descriptor object received via the Debug Adapter Protocol into a Uri that can be used to load its contents.
If the source descriptor is based on a path, a file Uri is returned.
If the source descriptor uses a reference number, a specific debug Uri (scheme &#39;debug&#39;) is constructed that requires a corresponding ContentProvider and a running debug session</p>
<p>If the &quot;Source&quot; descriptor has insufficient information for creating the Uri, an error is thrown.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">source</span><span>: </span><a class="type-ref" href="#DebugProtocolSource">DebugProtocolSource</a></td><td><div class="comment"><p>An object conforming to the <a href="https://microsoft.github.io/debug-adapter-protocol/specification#Types_Source">Source</a> type defined in the Debug Adapter Protocol.</p>
</div></td></tr>
<tr><td><span class="ident">session</span><span>?</span><span>: </span><a class="type-ref" href="#DebugSession">DebugSession</a></td><td><div class="comment"><p>An optional debug session that will be used when the source descriptor uses a reference number to load the contents from an active debug session.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>

## debug (cont. 6)

<tr><td><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>A uri that can be used to load the contents of the source.</p>
</div></td></tr>
</table>
</div>
</div>

## debug (cont. 7)

<a name="debug.registerDebugAdapterDescriptorFactory"></a><span class="ts" id=4262 data-target="#details-4262" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">registerDebugAdapterDescriptorFactory</span><span>(</span><span class="ident">debugType</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">factory</span><span>: </span><a class="type-ref" href="#DebugAdapterDescriptorFactory">DebugAdapterDescriptorFactory</a><span>)</span><span>: </span><a class="type-ref" href="#Disposable">Disposable</a></span>
<div class="details collapse" id="details-4262">
<div class="comment"><p>Register a <a href="#DebugAdapterDescriptorFactory">debug adapter descriptor factory</a> for a specific debug type.
An extension is only allowed to register a DebugAdapterDescriptorFactory for the debug type(s) defined by the extension. Otherwise an error is thrown.
Registering more than one DebugAdapterDescriptorFactory for a debug type results in an error.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">debugType</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The debug type for which the factory is registered.</p>
</div></td></tr>
<tr><td><span class="ident">factory</span><span>: </span><a class="type-ref" href="#DebugAdapterDescriptorFactory">DebugAdapterDescriptorFactory</a></td><td><div class="comment"><p>The <a href="#DebugAdapterDescriptorFactory">debug adapter descriptor factory</a> to register.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Disposable">Disposable</a></td><td><div class="comment"><p>A <a href="#Disposable">Disposable</a> that unregisters this factory when being disposed.</p>
</div></td></tr>
</table>
</div>
</div>
