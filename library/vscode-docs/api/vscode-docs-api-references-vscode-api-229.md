---
title: "VS Code API: <a name=\"DebugConsole\"></a><span class=\"code-item\" id=4171>DebugConsole</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"DebugConsole\"></a><span class=\"code-item\" id=4171>DebugConsole</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-228.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-230.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DebugConsole"></a><span class="code-item" id=4171>DebugConsole</span> (cont. 1).

## <a name="DebugConsole"></a><span class="code-item" id=4171>DebugConsole</span> (cont. 1)

<a name="DebugConsole.appendLine"></a><span class="ts" id=4176 data-target="#details-4176" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">appendLine</span><span>(</span><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-4176">
<div class="comment"><p>Append the given value and a line feed character
to the debug console.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>A string, falsy values will be printed.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="DebugConsoleMode"></a><span class="code-item" id=4222>DebugConsoleMode</span>

<div class="comment"><p>Debug console mode used by debug session, see <a href="#DebugSessionOptions">options</a>.</p>
</div>

#### Enumeration Members

<a name="DebugConsoleMode.Separate"></a><span class="ts" id=4223 data-target="#details-4223" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Separate</span><span>: </span><span class="type-literal">0</span></span>
<div class="details collapse" id="details-4223">
<div class="comment"><p>Debug session should have a separate debug console.</p>
</div>
</div>

<a name="DebugConsoleMode.MergeWithParent"></a><span class="ts" id=4224 data-target="#details-4224" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">MergeWithParent</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-4224">
<div class="comment"><p>Debug session should share debug console with its parent session.
This value has no effect for sessions which do not have a parent session.</p>
</div>
</div>

## <a name="DebugProtocolBreakpoint"></a><span class="code-item" id=4065>DebugProtocolBreakpoint</span>

<div class="comment"><p>A DebugProtocolBreakpoint is an opaque stand-in type for the <a href="https://microsoft.github.io/debug-adapter-protocol/specification#Types_Breakpoint">Breakpoint</a> type defined in the Debug Adapter Protocol.</p>
</div>

## <a name="DebugProtocolMessage"></a><span class="code-item" id=4063>DebugProtocolMessage</span>

<div class="comment"><p>A DebugProtocolMessage is an opaque stand-in type for the <a href="https://microsoft.github.io/debug-adapter-protocol/specification#Base_Protocol_ProtocolMessage">ProtocolMessage</a> type defined in the Debug Adapter Protocol.</p>
</div>

## <a name="DebugProtocolSource"></a><span class="code-item" id=4064>DebugProtocolSource</span>

<div class="comment"><p>A DebugProtocolSource is an opaque stand-in type for the <a href="https://microsoft.github.io/debug-adapter-protocol/specification#Types_Source">Source</a> type defined in the Debug Adapter Protocol.</p>
</div>
