---
title: "VS Code API: <a name=\"EventEmitter\"></a><span class=\"code-item\" id=477>EventEmitter&lt;T&gt;</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"EventEmitter\"></a><span class=\"code-item\" id=477>EventEmitter&lt;T&gt;</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-289.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-291.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="EventEmitter"></a><span class="code-item" id=477>EventEmitter&lt;T&gt;</span>.

## <a name="EventEmitter"></a><span class="code-item" id=477>EventEmitter&lt;T&gt;</span>

<div class="comment"><p>An event emitter can be used to create and manage an <a href="#Event">Event</a> for others
to subscribe to. One emitter always owns one event.</p>
<p>Use this class if you want to provide event from within your extension, for instance
inside a <a href="#TextDocumentContentProvider">TextDocumentContentProvider</a> or when providing
API to other extensions.</p>
</div>

#### Constructors

<a name="EventEmitter.EventEmitter"></a><span class="ts" id=480 data-target="#details-480" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">EventEmitter</span><span>&lt;</span>T<span>&gt;</span><span>(</span><span>)</span><span>: </span><a class="type-ref" href="#EventEmitter&amp;lt;T&amp;gt;">EventEmitter</a>&lt;<span class="type-ref">T</span>&gt;</span>
<div class="details collapse" id="details-480">
<div class="comment"></div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#EventEmitter&amp;lt;T&amp;gt;">EventEmitter</a>&lt;<span class="type-ref">T</span>&gt;</td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="EventEmitter.event"></a><span class="ts" id=482 data-target="#details-482" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">event</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<span class="type-ref">T</span>&gt;</span>
<div class="details collapse" id="details-482">
<div class="comment"><p>The event listeners can subscribe to.</p>
</div>
</div>

#### Methods

## <a name="EventEmitter"></a><span class="code-item" id=477>EventEmitter&lt;T&gt;</span> (cont. 1)

<a name="EventEmitter.dispose"></a><span class="ts" id=487 data-target="#details-487" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">dispose</span><span>(</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-487">
<div class="comment"><p>Dispose this object and free resources.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

<a name="EventEmitter.fire"></a><span class="ts" id=484 data-target="#details-484" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">fire</span><span>(</span><span class="ident">data</span><span>: </span><span class="type-ref">T</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-484">
<div class="comment"><p>Notify all subscribers of the <a href="#EventEmitter.event">event</a>. Failure
of one or more listener will not fail this function call.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">data</span><span>: </span><span class="type-ref">T</span></td><td><div class="comment"><p>The event object.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
