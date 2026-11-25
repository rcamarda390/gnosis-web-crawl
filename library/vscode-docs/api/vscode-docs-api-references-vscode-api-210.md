---
title: "VS Code API: <a name=\"CustomEditorProvider\"></a><span class=\"code-item\" id=2535>CustomEditorProvider&lt;T&gt;</span> (co"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"CustomEditorProvider\"></a><span class=\"code-item\" id=2535>CustomEditorProvider&lt;T&gt;</span> (co."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-209.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-211.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="CustomEditorProvider"></a><span class="code-item" id=2535>CustomEditorProvider&lt;T&gt;</span> (co.

## <a name="CustomEditorProvider"></a><span class="code-item" id=2535>CustomEditorProvider&lt;T&gt;</span> (cont. 13)

<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</td><td><div class="comment"><p>A <a href="#Thenable">Thenable</a> signaling that saving has completed.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="CustomExecution"></a><span class="code-item" id=2211>CustomExecution</span>

<div class="comment"><p>Class used to execute an extension callback as a task.</p>
</div>

#### Constructors

## <a name="CustomExecution"></a><span class="code-item" id=2211>CustomExecution</span> (cont. 1)

<a name="CustomExecution.CustomExecution"></a><span class="ts" id=2213 data-target="#details-2213" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">CustomExecution</span><span>(</span><span class="ident">callback</span><span>: </span>(resolvedDefinition: <a class="type-ref" href="#TaskDefinition">TaskDefinition</a>) =&gt; <span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#Pseudoterminal">Pseudoterminal</a>&gt;<span>)</span><span>: </span><a class="type-ref" href="#CustomExecution">CustomExecution</a></span>
<div class="details collapse" id="details-2213">
<div class="comment"><p>Constructs a CustomExecution task object. The callback will be executed when the task is run, at which point the
extension should return the Pseudoterminal it will &quot;run in&quot;. The task should wait to do further execution until
<a href="#Pseudoterminal.open">Pseudoterminal.open</a> is called. Task cancellation should be handled using
<a href="#Pseudoterminal.close">Pseudoterminal.close</a>. When the task is complete fire
<a href="#Pseudoterminal.onDidClose">Pseudoterminal.onDidClose</a>.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">callback</span><span>: </span>(resolvedDefinition: <a class="type-ref" href="#TaskDefinition">TaskDefinition</a>) =&gt; <span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#Pseudoterminal">Pseudoterminal</a>&gt;</td><td><div class="comment"><p>The callback that will be called when the task is started by a user. Any ${} style variables that
were in the task definition will be resolved and passed into the callback as <code>resolvedDefinition</code>.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#CustomExecution">CustomExecution</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="CustomReadonlyEditorProvider"></a><span class="code-item" id=2523>CustomReadonlyEditorProvider&lt;T&gt;</span>

<div class="comment"><p>Provider for readonly custom editors that use a custom document model.</p>
<p>Custom editors use <a href="#CustomDocument">CustomDocument</a> as their document model instead of a <a href="#TextDocument">TextDocument</a>.</p>
<p>You should use this type of custom editor when dealing with binary files or more complex scenarios. For simple
text based documents, use <a href="#CustomTextEditorProvider">CustomTextEditorProvider</a> instead.</p>
</div>

#### Methods
