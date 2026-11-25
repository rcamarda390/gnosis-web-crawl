---
title: "VS Code API: debug (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: debug (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-10.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-12.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: debug (cont. 1).

## debug (cont. 1)

<a name="debug.activeStackItem"></a><span class="ts" id=4295 data-target="#details-4295" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">activeStackItem</span><span>: </span><a class="type-ref" href="#DebugThread">DebugThread</a> &#124; <a class="type-ref" href="#DebugStackFrame">DebugStackFrame</a> &#124; <span class="type-intrinsic">undefined</span></span>
<div class="details collapse" id="details-4295">
<div class="comment"><p>The currently focused thread or stack frame, or <code>undefined</code> if no
thread or stack is focused. A thread can be focused any time there is
an active debug session, while a stack frame can only be focused when
a session is paused and the call stack has been retrieved.</p>
</div>
</div>

<a name="debug.breakpoints"></a><span class="ts" id=4289 data-target="#details-4289" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">breakpoints</span><span>: </span>readonly <a class="type-ref" href="#Breakpoint">Breakpoint</a>[]</span>
<div class="details collapse" id="details-4289">
<div class="comment"><p>List of breakpoints.</p>
</div>
</div>

#### Events

<a name="debug.onDidChangeActiveDebugSession"></a><span class="ts" id=4290 data-target="#details-4290" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeActiveDebugSession</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#DebugSession">DebugSession</a> &#124; <span class="type-intrinsic">undefined</span>&gt;</span>
<div class="details collapse" id="details-4290">
<div class="comment"><p>An <a href="#Event">Event</a> which fires when the <a href="#debug.activeDebugSession">active debug session</a>
has changed. <em>Note</em> that the event also fires when the active debug session changes
to <code>undefined</code>.</p>
</div>
</div>

## debug (cont. 2)

<a name="debug.onDidChangeActiveStackItem"></a><span class="ts" id=4296 data-target="#details-4296" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeActiveStackItem</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#DebugThread">DebugThread</a> &#124; <a class="type-ref" href="#DebugStackFrame">DebugStackFrame</a> &#124; <span class="type-intrinsic">undefined</span>&gt;</span>
<div class="details collapse" id="details-4296">
<div class="comment"><p>An event which fires when the <a href="#debug.activeStackItem">debug.activeStackItem</a> has changed.</p>
</div>
</div>

<a name="debug.onDidChangeBreakpoints"></a><span class="ts" id=4294 data-target="#details-4294" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeBreakpoints</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#BreakpointsChangeEvent">BreakpointsChangeEvent</a>&gt;</span>
<div class="details collapse" id="details-4294">
<div class="comment"><p>An <a href="#Event">Event</a> that is emitted when the set of breakpoints is added, removed, or changed.</p>
</div>
</div>

<a name="debug.onDidReceiveDebugSessionCustomEvent"></a><span class="ts" id=4292 data-target="#details-4292" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidReceiveDebugSessionCustomEvent</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#DebugSessionCustomEvent">DebugSessionCustomEvent</a>&gt;</span>
<div class="details collapse" id="details-4292">
<div class="comment"><p>An <a href="#Event">Event</a> which fires when a custom DAP event is received from the <a href="#DebugSession">debug session</a>.</p>
</div>
</div>
