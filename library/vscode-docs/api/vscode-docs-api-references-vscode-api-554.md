---
title: "VS Code API: <a name=\"TabInputWebview\"></a><span class=\"code-item\" id=4734>TabInputWebview</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TabInputWebview\"></a><span class=\"code-item\" id=4734>TabInputWebview</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-553.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-555.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TabInputWebview"></a><span class="code-item" id=4734>TabInputWebview</span>.

## <a name="TabInputWebview"></a><span class="code-item" id=4734>TabInputWebview</span>

<div class="comment"><p>The tab represents a webview.</p>
</div>

#### Constructors

<a name="TabInputWebview.TabInputWebview"></a><span class="ts" id=4736 data-target="#details-4736" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">TabInputWebview</span><span>(</span><span class="ident">viewType</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#TabInputWebview">TabInputWebview</a></span>
<div class="details collapse" id="details-4736">
<div class="comment"><p>Constructs a webview tab input with the given view type.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">viewType</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The type of webview. Maps to <a href="#WebviewPanel.viewType">WebviewPanel&#39;s viewType</a></p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#TabInputWebview">TabInputWebview</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="TabInputWebview.viewType"></a><span class="ts" id=4738 data-target="#details-4738" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">viewType</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4738">
<div class="comment"><p>The type of webview. Maps to <a href="#WebviewPanel.viewType">WebviewPanel&#39;s viewType</a></p>
</div>
</div>

## <a name="Task"></a><span class="code-item" id=2223>Task</span>

<div class="comment"><p>A task to execute</p>
</div>

#### Constructors

<a name="Task.Task"></a><span class="ts" id=2225 data-target="#details-2225" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Task</span><span>(</span><span class="ident">taskDefinition</span><span>: </span><a class="type-ref" href="#TaskDefinition">TaskDefinition</a>, <span class="ident">scope</span><span>: </span><a class="type-ref" href="#WorkspaceFolder">WorkspaceFolder</a> &#124; <a class="type-ref" href="#Global">Global</a> &#124; <a class="type-ref" href="#Workspace">Workspace</a>, <span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">source</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">execution</span><span>?</span><span>: </span><a class="type-ref" href="#ProcessExecution">ProcessExecution</a> &#124; <a class="type-ref" href="#ShellExecution">ShellExecution</a> &#124; <a class="type-ref" href="#CustomExecution">CustomExecution</a>, <span class="ident">problemMatchers</span><span>?</span><span>: </span><span class="type-intrinsic">string</span> &#124; <span class="type-intrinsic">string</span>[]<span>)</span><span>: </span><a class="type-ref" href="#Task">Task</a></span>
<div class="details collapse" id="details-2225">
<div class="comment"><p>Creates a new task.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">taskDefinition</span><span>: </span><a class="type-ref" href="#TaskDefinition">TaskDefinition</a></td><td><div class="comment"><p>The task definition as defined in the taskDefinitions extension point.</p>
</div></td></tr>
