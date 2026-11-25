---
title: "VS Code API: <a name=\"DebugSessionOptions\"></a><span class=\"code-item\" id=4225>DebugSessionOptions</span> (cont. 3)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"DebugSessionOptions\"></a><span class=\"code-item\" id=4225>DebugSessionOptions</span> (cont. 3)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-233.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-235.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DebugSessionOptions"></a><span class="code-item" id=4225>DebugSessionOptions</span> (cont. 3).

## <a name="DebugSessionOptions"></a><span class="code-item" id=4225>DebugSessionOptions</span> (cont. 3)

<a name="DebugSessionOptions.testRun"></a><span class="ts" id=4235 data-target="#details-4235" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">testRun</span><span>?</span><span>: </span><a class="type-ref" href="#TestRun">TestRun</a></span>
<div class="details collapse" id="details-4235">
<div class="comment"><p>Signals to the editor that the debug session was started from a test run
request. This is used to link the lifecycle of the debug session and
test run in UI actions.</p>
</div>
</div>

## <a name="DebugStackFrame"></a><span class="code-item" id=4246>DebugStackFrame</span>

<div class="comment"><p>Represents a stack frame in a debug session.</p>
</div>

#### Properties

<a name="DebugStackFrame.frameId"></a><span class="ts" id=4254 data-target="#details-4254" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">frameId</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-4254">
<div class="comment"><p>ID of the stack frame in the debug protocol.</p>
</div>
</div>

<a name="DebugStackFrame.session"></a><span class="ts" id=4252 data-target="#details-4252" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">session</span><span>: </span><a class="type-ref" href="#DebugSession">DebugSession</a></span>
<div class="details collapse" id="details-4252">
<div class="comment"><p>Debug session for thread.</p>
</div>
</div>

<a name="DebugStackFrame.threadId"></a><span class="ts" id=4253 data-target="#details-4253" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">threadId</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-4253">
<div class="comment"><p>ID of the associated thread in the debug protocol.</p>
</div>
</div>

## <a name="DebugThread"></a><span class="code-item" id=4239>DebugThread</span>

<div class="comment"><p>Represents a thread in a debug session.</p>
</div>

#### Properties

<a name="DebugThread.session"></a><span class="ts" id=4244 data-target="#details-4244" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">session</span><span>: </span><a class="type-ref" href="#DebugSession">DebugSession</a></span>
<div class="details collapse" id="details-4244">
<div class="comment"><p>Debug session for thread.</p>
</div>
</div>

<a name="DebugThread.threadId"></a><span class="ts" id=4245 data-target="#details-4245" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">threadId</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-4245">
<div class="comment"><p>ID of the associated thread in the debug protocol.</p>
</div>
</div>

## <a name="Declaration"></a><span class="code-item" id=693>Declaration</span>

<div class="comment"><p>The declaration of a symbol representation as one or many <a href="#Location">locations</a>
or <a href="#LocationLink">location links</a>.</p>
</div>

<a name="Declaration"></a><span class="ts" id=693 data-target="#details-693" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Declaration</span><span>: </span><a class="type-ref" href="#Location">Location</a> &#124; <a class="type-ref" href="#Location">Location</a>[] &#124; <a class="type-ref" href="#LocationLink">LocationLink</a>[]</span>

## <a name="DeclarationCoverage"></a><span class="code-item" id=4705>DeclarationCoverage</span>

<div class="comment"><p>Contains coverage information for a declaration. Depending on the reporter
and language, this may be types such as functions, methods, or namespaces.</p>
</div>

#### Constructors
