---
title: "VS Code API: tasks (cont. 4)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: tasks (cont. 4)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-66.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-68.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: tasks (cont. 4).

## tasks (cont. 4)

<a name="tasks.registerTaskProvider"></a><span class="ts" id=2277 data-target="#details-2277" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">registerTaskProvider</span><span>(</span><span class="ident">type</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">provider</span><span>: </span><a class="type-ref" href="#TaskProvider&amp;lt;T&amp;gt;">TaskProvider</a><span>)</span><span>: </span><a class="type-ref" href="#Disposable">Disposable</a></span>
<div class="details collapse" id="details-2277">
<div class="comment"><p>Register a task provider.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">type</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The task kind type this provider is registered for.</p>
</div></td></tr>
<tr><td><span class="ident">provider</span><span>: </span><a class="type-ref" href="#TaskProvider&amp;lt;T&amp;gt;">TaskProvider</a></td><td><div class="comment"><p>A task provider.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Disposable">Disposable</a></td><td><div class="comment"><p>A <a href="#Disposable">Disposable</a> that unregisters this provider when being disposed.</p>
</div></td></tr>
</table>
</div>
</div>

## tests

<div class="comment"><p>Namespace for testing functionality. Tests are published by registering
<a href="#TestController">TestController</a> instances, then adding <a href="#TestItem">TestItems</a>.
Controllers may also describe how to run tests by creating one or more
<a href="#TestRunProfile">TestRunProfile</a> instances.</p>
</div>

#### Functions

<a name="tests.createTestController"></a><span class="ts" id=4472 data-target="#details-4472" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">createTestController</span><span>(</span><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#TestController">TestController</a></span>
<div class="details collapse" id="details-4472">
<div class="comment"><p>Creates a new test controller.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>Identifier for the controller, must be globally unique.</p>
</div></td></tr>
<tr><td><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>A human-readable label for the controller.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#TestController">TestController</a></td><td><div class="comment"><p>An instance of the <a href="#TestController">TestController</a>.</p>
</div></td></tr>
</table>
</div>
</div>
