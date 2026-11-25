---
title: "VS Code API: scm (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: scm (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-64.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-66.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: scm (cont. 1).

## scm (cont. 1)

<a name="scm.createSourceControl"></a><span class="ts" id=4058 data-target="#details-4058" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">createSourceControl</span><span>(</span><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">rootUri</span><span>?</span><span>: </span><a class="type-ref" href="#Uri">Uri</a><span>)</span><span>: </span><a class="type-ref" href="#SourceControl">SourceControl</a></span>
<div class="details collapse" id="details-4058">
<div class="comment"><p>Creates a new <a href="#SourceControl">source control</a> instance.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>An <code>id</code> for the source control. Something short, e.g.: <code>git</code>.</p>
</div></td></tr>
<tr><td><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>A human-readable string for the source control. E.g.: <code>Git</code>.</p>
</div></td></tr>
<tr><td><span class="ident">rootUri</span><span>?</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>An optional Uri of the root of the source control. E.g.: <code>Uri.parse(workspaceRoot)</code>.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#SourceControl">SourceControl</a></td><td><div class="comment"><p>An instance of <a href="#SourceControl">source control</a>.</p>
</div></td></tr>
</table>
</div>
</div>

## tasks

<div class="comment"><p>Namespace for tasks functionality.</p>
</div>

#### Variables

<a name="tasks.taskExecutions"></a><span class="ts" id=2286 data-target="#details-2286" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">taskExecutions</span><span>: </span>readonly <a class="type-ref" href="#TaskExecution">TaskExecution</a>[]</span>
<div class="details collapse" id="details-2286">
<div class="comment"><p>The currently active task executions or an empty array.</p>
</div>
</div>

#### Events

<a name="tasks.onDidEndTask"></a><span class="ts" id=2288 data-target="#details-2288" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidEndTask</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#TaskEndEvent">TaskEndEvent</a>&gt;</span>
<div class="details collapse" id="details-2288">
<div class="comment"><p>Fires when a task ends.</p>
</div>
</div>

<a name="tasks.onDidEndTaskProcess"></a><span class="ts" id=2290 data-target="#details-2290" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidEndTaskProcess</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#TaskProcessEndEvent">TaskProcessEndEvent</a>&gt;</span>
<div class="details collapse" id="details-2290">
<div class="comment"><p>Fires when the underlying process has ended.
This event will not fire for tasks that don&#39;t
execute an underlying process.</p>
</div>
</div>
