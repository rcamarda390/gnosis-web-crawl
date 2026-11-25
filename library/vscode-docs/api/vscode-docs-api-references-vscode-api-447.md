---
title: "VS Code API: <a name=\"NotebookRange\"></a><span class=\"code-item\" id=3811>NotebookRange</span> (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"NotebookRange\"></a><span class=\"code-item\" id=3811>NotebookRange</span> (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-446.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-448.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="NotebookRange"></a><span class="code-item" id=3811>NotebookRange</span> (cont. 2).

## <a name="NotebookRange"></a><span class="code-item" id=3811>NotebookRange</span> (cont. 2)

<a name="NotebookRange.with"></a><span class="ts" id=3820 data-target="#details-3820" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">with</span><span>(</span><span class="ident">change</span><span>: </span>{end: <span class="type-intrinsic">number</span>, start: <span class="type-intrinsic">number</span>}<span>)</span><span>: </span><a class="type-ref" href="#NotebookRange">NotebookRange</a></span>
<div class="details collapse" id="details-3820">
<div class="comment"><p>Derive a new range for this range.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">change</span><span>: </span>{end: <span class="type-intrinsic">number</span>, start: <span class="type-intrinsic">number</span>}</td><td><div class="comment"><p>An object that describes a change to this range.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#NotebookRange">NotebookRange</a></td><td><div class="comment"><p>A range that reflects the given change. Will return <code>this</code> range if the change
is not changing anything.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="NotebookRendererMessaging"></a><span class="code-item" id=3731>NotebookRendererMessaging</span>

<div class="comment"><p>Renderer messaging is used to communicate with a single renderer. It&#39;s returned from <a href="#notebooks.createRendererMessaging">notebooks.createRendererMessaging</a>.</p>
</div>

#### Events

<a name="NotebookRendererMessaging.onDidReceiveMessage"></a><span class="ts" id=3732 data-target="#details-3732" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidReceiveMessage</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;{editor: <a class="type-ref" href="#NotebookEditor">NotebookEditor</a>, message: <span class="type-intrinsic">any</span>}&gt;</span>
<div class="details collapse" id="details-3732">
<div class="comment"><p>An event that fires when a message is received from a renderer.</p>
</div>
</div>

#### Methods

## <a name="NotebookRendererMessaging"></a><span class="code-item" id=3731>NotebookRendererMessaging</span> (cont. 1)

<a name="NotebookRendererMessaging.postMessage"></a><span class="ts" id=3737 data-target="#details-3737" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">postMessage</span><span>(</span><span class="ident">message</span><span>: </span><span class="type-intrinsic">any</span>, <span class="ident">editor</span><span>?</span><span>: </span><a class="type-ref" href="#NotebookEditor">NotebookEditor</a><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">boolean</span>&gt;</span>
<div class="details collapse" id="details-3737">
<div class="comment"><p>Send a message to one or all renderer.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">message</span><span>: </span><span class="type-intrinsic">any</span></td><td><div class="comment"><p>Message to send</p>
</div></td></tr>
<tr><td><span class="ident">editor</span><span>?</span><span>: </span><a class="type-ref" href="#NotebookEditor">NotebookEditor</a></td><td><div class="comment"><p>Editor to target with the message. If not provided, the
message is sent to all renderers.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">boolean</span>&gt;</td><td><div class="comment"><p>a boolean indicating whether the message was successfully
delivered to any renderer.</p>
</div></td></tr>
</table>
</div>
</div>
