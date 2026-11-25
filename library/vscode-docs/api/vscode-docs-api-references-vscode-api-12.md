---
title: "VS Code API: debug (cont. 3)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: debug (cont. 3)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-11.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-13.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: debug (cont. 3).

## debug (cont. 3)

<a name="debug.onDidStartDebugSession"></a><span class="ts" id=4291 data-target="#details-4291" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidStartDebugSession</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#DebugSession">DebugSession</a>&gt;</span>
<div class="details collapse" id="details-4291">
<div class="comment"><p>An <a href="#Event">Event</a> which fires when a new <a href="#DebugSession">debug session</a> has been started.</p>
</div>
</div>

<a name="debug.onDidTerminateDebugSession"></a><span class="ts" id=4293 data-target="#details-4293" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidTerminateDebugSession</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#DebugSession">DebugSession</a>&gt;</span>
<div class="details collapse" id="details-4293">
<div class="comment"><p>An <a href="#Event">Event</a> which fires when a <a href="#DebugSession">debug session</a> has terminated.</p>
</div>
</div>

#### Functions

## debug (cont. 4)

<a name="debug.addBreakpoints"></a><span class="ts" id=4278 data-target="#details-4278" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">addBreakpoints</span><span>(</span><span class="ident">breakpoints</span><span>: </span>readonly <a class="type-ref" href="#Breakpoint">Breakpoint</a>[]<span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-4278">
<div class="comment"><p>Add breakpoints.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">breakpoints</span><span>: </span>readonly <a class="type-ref" href="#Breakpoint">Breakpoint</a>[]</td><td><div class="comment"><p>The breakpoints to add.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
