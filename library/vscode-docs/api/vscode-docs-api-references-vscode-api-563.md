---
title: "VS Code API: <a name=\"TaskRevealKind\"></a><span class=\"code-item\" id=2126>TaskRevealKind</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TaskRevealKind\"></a><span class=\"code-item\" id=2126>TaskRevealKind</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-562.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-564.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TaskRevealKind"></a><span class="code-item" id=2126>TaskRevealKind</span>.

## <a name="TaskRevealKind"></a><span class="code-item" id=2126>TaskRevealKind</span>

<div class="comment"><p>Controls the behaviour of the terminal&#39;s visibility.</p>
</div>

#### Enumeration Members

<a name="TaskRevealKind.Always"></a><span class="ts" id=2127 data-target="#details-2127" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Always</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-2127">
<div class="comment"><p>Always brings the terminal to front if the task is executed.</p>
</div>
</div>

<a name="TaskRevealKind.Silent"></a><span class="ts" id=2128 data-target="#details-2128" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Silent</span><span>: </span><span class="type-literal">2</span></span>
<div class="details collapse" id="details-2128">
<div class="comment"><p>Only brings the terminal to front if a problem is detected executing the task
(e.g. the task couldn&#39;t be started because).</p>
</div>
</div>

<a name="TaskRevealKind.Never"></a><span class="ts" id=2129 data-target="#details-2129" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Never</span><span>: </span><span class="type-literal">3</span></span>
<div class="details collapse" id="details-2129">
<div class="comment"><p>The terminal never comes to front when the task is executed.</p>
</div>
</div>

## <a name="TaskScope"></a><span class="code-item" id=2218>TaskScope</span>

<div class="comment"><p>The scope of a task.</p>
</div>

#### Enumeration Members

<a name="TaskScope.Global"></a><span class="ts" id=2219 data-target="#details-2219" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Global</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-2219">
<div class="comment"><p>The task is a global task. Global tasks are currently not supported.</p>
</div>
</div>

<a name="TaskScope.Workspace"></a><span class="ts" id=2220 data-target="#details-2220" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Workspace</span><span>: </span><span class="type-literal">2</span></span>
<div class="details collapse" id="details-2220">
<div class="comment"><p>The task is a workspace task</p>
</div>
</div>

## <a name="TaskStartEvent"></a><span class="code-item" id=2262>TaskStartEvent</span>

<div class="comment"><p>An event signaling the start of a task execution.</p>
<p>This interface is not intended to be implemented.</p>
</div>

#### Properties

<a name="TaskStartEvent.execution"></a><span class="ts" id=2263 data-target="#details-2263" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">execution</span><span>: </span><a class="type-ref" href="#TaskExecution">TaskExecution</a></span>
<div class="details collapse" id="details-2263">
<div class="comment"><p>The task item representing the task that got started.</p>
</div>
</div>
