---
title: "VS Code API: <a name=\"TaskPresentationOptions\"></a><span class=\"code-item\" id=2134>TaskPresentationOptions</span> (cont."
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TaskPresentationOptions\"></a><span class=\"code-item\" id=2134>TaskPresentationOptions</span> (cont.."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-560.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-562.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TaskPresentationOptions"></a><span class="code-item" id=2134>TaskPresentationOptions</span> (cont..

## <a name="TaskPresentationOptions"></a><span class="code-item" id=2134>TaskPresentationOptions</span> (cont. 1)

<a name="TaskPresentationOptions.panel"></a><span class="ts" id=2138 data-target="#details-2138" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">panel</span><span>?</span><span>: </span><a class="type-ref" href="#TaskPanelKind">TaskPanelKind</a></span>
<div class="details collapse" id="details-2138">
<div class="comment"><p>Controls if the task panel is used for this task only (dedicated),
shared between tasks (shared) or if a new panel is created on
every task execution (new). Defaults to <code>TaskInstanceKind.Shared</code></p>
</div>
</div>

<a name="TaskPresentationOptions.reveal"></a><span class="ts" id=2135 data-target="#details-2135" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">reveal</span><span>?</span><span>: </span><a class="type-ref" href="#TaskRevealKind">TaskRevealKind</a></span>
<div class="details collapse" id="details-2135">
<div class="comment"><p>Controls whether the task output is reveal in the user interface.
Defaults to <code>RevealKind.Always</code>.</p>
</div>
</div>

<a name="TaskPresentationOptions.showReuseMessage"></a><span class="ts" id=2139 data-target="#details-2139" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">showReuseMessage</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-2139">
<div class="comment"><p>Controls whether to show the &quot;Terminal will be reused by tasks, press any key to close it&quot; message.</p>
</div>
</div>

## <a name="TaskProcessEndEvent"></a><span class="code-item" id=2269>TaskProcessEndEvent</span>

<div class="comment"><p>An event signaling the end of a process execution
triggered through a task</p>
</div>

#### Properties

<a name="TaskProcessEndEvent.execution"></a><span class="ts" id=2270 data-target="#details-2270" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">execution</span><span>: </span><a class="type-ref" href="#TaskExecution">TaskExecution</a></span>
<div class="details collapse" id="details-2270">
<div class="comment"><p>The task execution for which the process got started.</p>
</div>
</div>

<a name="TaskProcessEndEvent.exitCode"></a><span class="ts" id=2271 data-target="#details-2271" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">exitCode</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-2271">
<div class="comment"><p>The process&#39;s exit code. Will be <code>undefined</code> when the task is terminated.</p>
</div>
</div>

## <a name="TaskProcessStartEvent"></a><span class="code-item" id=2266>TaskProcessStartEvent</span>

<div class="comment"><p>An event signaling the start of a process execution
triggered through a task</p>
</div>

#### Properties

<a name="TaskProcessStartEvent.execution"></a><span class="ts" id=2267 data-target="#details-2267" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">execution</span><span>: </span><a class="type-ref" href="#TaskExecution">TaskExecution</a></span>
<div class="details collapse" id="details-2267">
<div class="comment"><p>The task execution for which the process got started.</p>
</div>
</div>

<a name="TaskProcessStartEvent.processId"></a><span class="ts" id=2268 data-target="#details-2268" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">processId</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-2268">
<div class="comment"><p>The underlying process id.</p>
</div>
</div>
