---
title: "VS Code API: <a name=\"Task\"></a><span class=\"code-item\" id=2223>Task</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"Task\"></a><span class=\"code-item\" id=2223>Task</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-554.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-556.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="Task"></a><span class="code-item" id=2223>Task</span> (cont. 1).

## <a name="Task"></a><span class="code-item" id=2223>Task</span> (cont. 1)

<tr><td><span class="ident">scope</span><span>: </span><a class="type-ref" href="#WorkspaceFolder">WorkspaceFolder</a> &#124; <a class="type-ref" href="#Global">Global</a> &#124; <a class="type-ref" href="#Workspace">Workspace</a></td><td><div class="comment"><p>Specifies the task&#39;s scope. It is either a global or a workspace task or a task for a specific workspace folder. Global tasks are currently not supported.</p>
</div></td></tr>
<tr><td><span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The task&#39;s name. Is presented in the user interface.</p>
</div></td></tr>
<tr><td><span class="ident">source</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The task&#39;s source (e.g. &#39;gulp&#39;, &#39;npm&#39;, ...). Is presented in the user interface.</p>
</div></td></tr>
<tr><td><span class="ident">execution</span><span>?</span><span>: </span><a class="type-ref" href="#ProcessExecution">ProcessExecution</a> &#124; <a class="type-ref" href="#ShellExecution">ShellExecution</a> &#124; <a class="type-ref" href="#CustomExecution">CustomExecution</a></td><td><div class="comment"><p>The process or shell execution.</p>
</div></td></tr>
<tr><td><span class="ident">problemMatchers</span><span>?</span><span>: </span><span class="type-intrinsic">string</span> &#124; <span class="type-intrinsic">string</span>[]</td><td><div class="comment"><p>the names of problem matchers to use, like &#39;$tsc&#39;
 or &#39;$eslint&#39;. Problem matchers can be contributed by an extension using
 the <code>problemMatchers</code> extension point.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Task">Task</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="Task"></a><span class="code-item" id=2223>Task</span> (cont. 2)

<a name="Task.Task"></a><span class="ts" id=2232 data-target="#details-2232" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Task</span><span>(</span><span class="ident">taskDefinition</span><span>: </span><a class="type-ref" href="#TaskDefinition">TaskDefinition</a>, <span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">source</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">execution</span><span>?</span><span>: </span><a class="type-ref" href="#ProcessExecution">ProcessExecution</a> &#124; <a class="type-ref" href="#ShellExecution">ShellExecution</a>, <span class="ident">problemMatchers</span><span>?</span><span>: </span><span class="type-intrinsic">string</span> &#124; <span class="type-intrinsic">string</span>[]<span>)</span><span>: </span><a class="type-ref" href="#Task">Task</a></span>
<div class="details collapse" id="details-2232">
<div class="comment"><p>Creates a new task.</p>
<ul>
<li><em>deprecated</em> - Use the new constructors that allow specifying a scope for the task.</li>
</ul>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">taskDefinition</span><span>: </span><a class="type-ref" href="#TaskDefinition">TaskDefinition</a></td><td><div class="comment"><p>The task definition as defined in the taskDefinitions extension point.</p>
</div></td></tr>
<tr><td><span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The task&#39;s name. Is presented in the user interface.</p>
</div></td></tr>
<tr><td><span class="ident">source</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The task&#39;s source (e.g. &#39;gulp&#39;, &#39;npm&#39;, ...). Is presented in the user interface.</p>
</div></td></tr>
