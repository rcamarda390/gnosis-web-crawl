---
title: "VS Code API: tasks (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: tasks (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-65.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-67.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: tasks (cont. 1).

## tasks (cont. 1)

<a name="tasks.onDidStartTask"></a><span class="ts" id=2287 data-target="#details-2287" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidStartTask</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#TaskStartEvent">TaskStartEvent</a>&gt;</span>
<div class="details collapse" id="details-2287">
<div class="comment"><p>Fires when a task starts.</p>
</div>
</div>

<a name="tasks.onDidStartTaskProcess"></a><span class="ts" id=2289 data-target="#details-2289" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidStartTaskProcess</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#TaskProcessStartEvent">TaskProcessStartEvent</a>&gt;</span>
<div class="details collapse" id="details-2289">
<div class="comment"><p>Fires when the underlying process has been started.
This event will not fire for tasks that don&#39;t
execute an underlying process.</p>
</div>
</div>

#### Functions

## tasks (cont. 2)

<a name="tasks.executeTask"></a><span class="ts" id=2284 data-target="#details-2284" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">executeTask</span><span>(</span><span class="ident">task</span><span>: </span><a class="type-ref" href="#Task">Task</a><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#TaskExecution">TaskExecution</a>&gt;</span>
<div class="details collapse" id="details-2284">
<div class="comment"><p>Executes a task that is managed by the editor. The returned
task execution can be used to terminate the task.</p>
<ul>
<li><em>throws</em> - When running a ShellExecution or a ProcessExecution
task in an environment where a new process cannot be started.
In such an environment, only CustomExecution tasks can be run.</li>
</ul>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">task</span><span>: </span><a class="type-ref" href="#Task">Task</a></td><td><div class="comment"><p>the task to execute</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#TaskExecution">TaskExecution</a>&gt;</td><td><div class="comment"><p>A thenable that resolves to a task execution.</p>
</div></td></tr>
</table>
</div>
</div>

## tasks (cont. 3)

<a name="tasks.fetchTasks"></a><span class="ts" id=2281 data-target="#details-2281" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">fetchTasks</span><span>(</span><span class="ident">filter</span><span>?</span><span>: </span><a class="type-ref" href="#TaskFilter">TaskFilter</a><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#Task">Task</a>[]&gt;</span>
<div class="details collapse" id="details-2281">
<div class="comment"><p>Fetches all tasks available in the systems. This includes tasks
from <code>tasks.json</code> files as well as tasks from task providers
contributed through extensions.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">filter</span><span>?</span><span>: </span><a class="type-ref" href="#TaskFilter">TaskFilter</a></td><td><div class="comment"><p>Optional filter to select tasks of a certain type or version.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#Task">Task</a>[]&gt;</td><td><div class="comment"><p>A thenable that resolves to an array of tasks.</p>
</div></td></tr>
</table>
</div>
</div>
