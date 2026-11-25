---
title: "VS Code API: <a name=\"Task\"></a><span class=\"code-item\" id=2223>Task</span> (cont. 3)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"Task\"></a><span class=\"code-item\" id=2223>Task</span> (cont. 3)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-555.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-557.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="Task"></a><span class="code-item" id=2223>Task</span> (cont. 3).

## <a name="Task"></a><span class="code-item" id=2223>Task</span> (cont. 3)

<tr><td><span class="ident">execution</span><span>?</span><span>: </span><a class="type-ref" href="#ProcessExecution">ProcessExecution</a> &#124; <a class="type-ref" href="#ShellExecution">ShellExecution</a></td><td><div class="comment"><p>The process or shell execution.</p>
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

#### Properties

<a name="Task.definition"></a><span class="ts" id=2238 data-target="#details-2238" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">definition</span><span>: </span><a class="type-ref" href="#TaskDefinition">TaskDefinition</a></span>
<div class="details collapse" id="details-2238">
<div class="comment"><p>The task&#39;s definition.</p>
</div>
</div>

<a name="Task.detail"></a><span class="ts" id=2241 data-target="#details-2241" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">detail</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-2241">
<div class="comment"><p>A human-readable string which is rendered less prominently on a separate line in places
where the task&#39;s name is displayed. Supports rendering of <a href="#ThemeIcon">theme icons</a>
via the <code>$(&lt;name&gt;)</code>-syntax.</p>
</div>
</div>

## <a name="Task"></a><span class="code-item" id=2223>Task</span> (cont. 4)

<a name="Task.execution"></a><span class="ts" id=2242 data-target="#details-2242" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">execution</span><span>?</span><span>: </span><a class="type-ref" href="#ProcessExecution">ProcessExecution</a> &#124; <a class="type-ref" href="#ShellExecution">ShellExecution</a> &#124; <a class="type-ref" href="#CustomExecution">CustomExecution</a></span>
<div class="details collapse" id="details-2242">
<div class="comment"><p>The task&#39;s execution engine</p>
</div>
</div>

<a name="Task.group"></a><span class="ts" id=2245 data-target="#details-2245" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">group</span><span>?</span><span>: </span><a class="type-ref" href="#TaskGroup">TaskGroup</a></span>
<div class="details collapse" id="details-2245">
<div class="comment"><p>The task group this tasks belongs to. See TaskGroup
for a predefined set of available groups.
Defaults to undefined meaning that the task doesn&#39;t
belong to any special group.</p>
</div>
</div>

<a name="Task.isBackground"></a><span class="ts" id=2243 data-target="#details-2243" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">isBackground</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-2243">
<div class="comment"><p>Whether the task is a background task or not.</p>
</div>
</div>

<a name="Task.name"></a><span class="ts" id=2240 data-target="#details-2240" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-2240">
<div class="comment"><p>The task&#39;s name</p>
</div>
</div>
