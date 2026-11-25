---
title: "VS Code API: <a name=\"Task\"></a><span class=\"code-item\" id=2223>Task</span> (cont. 5)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"Task\"></a><span class=\"code-item\" id=2223>Task</span> (cont. 5)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-556.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-558.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="Task"></a><span class="code-item" id=2223>Task</span> (cont. 5).

## <a name="Task"></a><span class="code-item" id=2223>Task</span> (cont. 5)

<a name="Task.presentationOptions"></a><span class="ts" id=2246 data-target="#details-2246" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">presentationOptions</span><span>: </span><a class="type-ref" href="#TaskPresentationOptions">TaskPresentationOptions</a></span>
<div class="details collapse" id="details-2246">
<div class="comment"><p>The presentation options. Defaults to an empty literal.</p>
</div>
</div>

<a name="Task.problemMatchers"></a><span class="ts" id=2247 data-target="#details-2247" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">problemMatchers</span><span>: </span><span class="type-intrinsic">string</span>[]</span>
<div class="details collapse" id="details-2247">
<div class="comment"><p>The problem matchers attached to the task. Defaults to an empty
array.</p>
</div>
</div>

<a name="Task.runOptions"></a><span class="ts" id=2248 data-target="#details-2248" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">runOptions</span><span>: </span><a class="type-ref" href="#RunOptions">RunOptions</a></span>
<div class="details collapse" id="details-2248">
<div class="comment"><p>Run options for the task</p>
</div>
</div>

<a name="Task.scope"></a><span class="ts" id=2239 data-target="#details-2239" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">scope</span><span>: </span><a class="type-ref" href="#WorkspaceFolder">WorkspaceFolder</a> &#124; <a class="type-ref" href="#Global">Global</a> &#124; <a class="type-ref" href="#Workspace">Workspace</a></span>
<div class="details collapse" id="details-2239">
<div class="comment"><p>The task&#39;s scope.</p>
</div>
</div>

## <a name="Task"></a><span class="code-item" id=2223>Task</span> (cont. 6)

<a name="Task.source"></a><span class="ts" id=2244 data-target="#details-2244" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">source</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-2244">
<div class="comment"><p>A human-readable string describing the source of this shell task, e.g. &#39;gulp&#39;
or &#39;npm&#39;. Supports rendering of <a href="#ThemeIcon">theme icons</a> via the <code>$(&lt;name&gt;)</code>-syntax.</p>
</div>
</div>
