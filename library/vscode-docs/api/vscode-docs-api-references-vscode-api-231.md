---
title: "VS Code API: <a name=\"DebugSession\"></a><span class=\"code-item\" id=4072>DebugSession</span> (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"DebugSession\"></a><span class=\"code-item\" id=4072>DebugSession</span> (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-230.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-232.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DebugSession"></a><span class="code-item" id=4072>DebugSession</span> (cont. 2).

## <a name="DebugSession"></a><span class="code-item" id=4072>DebugSession</span> (cont. 2)

<a name="DebugSession.customRequest"></a><span class="ts" id=4080 data-target="#details-4080" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">customRequest</span><span>(</span><span class="ident">command</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">args</span><span>?</span><span>: </span><span class="type-intrinsic">any</span><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">any</span>&gt;</span>
<div class="details collapse" id="details-4080">
<div class="comment"><p>Send a custom request to the debug adapter.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">command</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"></div></td></tr>
<tr><td><span class="ident">args</span><span>?</span><span>: </span><span class="type-intrinsic">any</span></td><td><div class="comment"></div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">any</span>&gt;</td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="DebugSession"></a><span class="code-item" id=4072>DebugSession</span> (cont. 3)

<a name="DebugSession.getDebugProtocolBreakpoint"></a><span class="ts" id=4084 data-target="#details-4084" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">getDebugProtocolBreakpoint</span><span>(</span><span class="ident">breakpoint</span><span>: </span><a class="type-ref" href="#Breakpoint">Breakpoint</a><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#DebugProtocolBreakpoint">DebugProtocolBreakpoint</a>&gt;</span>
<div class="details collapse" id="details-4084">
<div class="comment"><p>Maps a breakpoint in the editor to the corresponding Debug Adapter Protocol (DAP) breakpoint that is managed by the debug adapter of the debug session.
If no DAP breakpoint exists (either because the editor breakpoint was not yet registered or because the debug adapter is not interested in the breakpoint), the value <code>undefined</code> is returned.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">breakpoint</span><span>: </span><a class="type-ref" href="#Breakpoint">Breakpoint</a></td><td><div class="comment"><p>A <a href="#Breakpoint">Breakpoint</a> in the editor.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#DebugProtocolBreakpoint">DebugProtocolBreakpoint</a>&gt;</td><td><div class="comment"><p>A promise that resolves to the Debug Adapter Protocol breakpoint or <code>undefined</code>.</p>
</div></td></tr>
</table>
</div>
</div>
