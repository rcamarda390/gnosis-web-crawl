---
title: "VS Code API: <a name=\"TaskProvider\"></a><span class=\"code-item\" id=2249>TaskProvider&lt;T&gt;</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TaskProvider\"></a><span class=\"code-item\" id=2249>TaskProvider&lt;T&gt;</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-561.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-563.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TaskProvider"></a><span class="code-item" id=2249>TaskProvider&lt;T&gt;</span>.

## <a name="TaskProvider"></a><span class="code-item" id=2249>TaskProvider&lt;T&gt;</span>

<div class="comment"><p>A task provider allows to add tasks to the task service.
A task provider is registered via <a href="#tasks.registerTaskProvider">tasks.registerTaskProvider</a>.</p>
</div>

#### Methods

<a name="TaskProvider.provideTasks"></a><span class="ts" id=2252 data-target="#details-2252" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">provideTasks</span><span>(</span><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<span class="type-ref">T</span>[]&gt;</span>
<div class="details collapse" id="details-2252">
<div class="comment"><p>Provides tasks.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<span class="type-ref">T</span>[]&gt;</td><td><div class="comment"><p>an array of tasks</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="TaskProvider"></a><span class="code-item" id=2249>TaskProvider&lt;T&gt;</span> (cont. 1)

<a name="TaskProvider.resolveTask"></a><span class="ts" id=2255 data-target="#details-2255" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">resolveTask</span><span>(</span><span class="ident">task</span><span>: </span><span class="type-ref">T</span>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<span class="type-ref">T</span>&gt;</span>
<div class="details collapse" id="details-2255">
<div class="comment"><p>Resolves a task that has no <a href="#Task.execution">execution</a> set. Tasks are
often created from information found in the <code>tasks.json</code>-file. Such tasks miss
the information on how to execute them and a task provider must fill in
the missing information in the <code>resolveTask</code>-method. This method will not be
called for tasks returned from the above <code>provideTasks</code> method since those
tasks are always fully resolved. A valid default implementation for the
<code>resolveTask</code> method is to return <code>undefined</code>.</p>
<p>Note that when filling in the properties of <code>task</code>, you <em>must</em> be sure to
use the exact same <code>TaskDefinition</code> and not create a new one. Other properties
may be changed.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">task</span><span>: </span><span class="type-ref">T</span></td><td><div class="comment"><p>The task to resolve.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>

## <a name="TaskProvider"></a><span class="code-item" id=2249>TaskProvider&lt;T&gt;</span> (cont. 2)

<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<span class="type-ref">T</span>&gt;</td><td><div class="comment"><p>The resolved task</p>
</div></td></tr>
</table>
</div>
</div>
