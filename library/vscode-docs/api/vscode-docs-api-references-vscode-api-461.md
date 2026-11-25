---
title: "VS Code API: <a name=\"ProcessExecution\"></a><span class=\"code-item\" id=2163>ProcessExecution</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"ProcessExecution\"></a><span class=\"code-item\" id=2163>ProcessExecution</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-460.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-462.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="ProcessExecution"></a><span class="code-item" id=2163>ProcessExecution</span>.

## <a name="ProcessExecution"></a><span class="code-item" id=2163>ProcessExecution</span>

<div class="comment"><p>The execution of a task happens as an external process
without shell interaction.</p>
</div>

#### Constructors

<a name="ProcessExecution.ProcessExecution"></a><span class="ts" id=2165 data-target="#details-2165" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">ProcessExecution</span><span>(</span><span class="ident">process</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">options</span><span>?</span><span>: </span><a class="type-ref" href="#ProcessExecutionOptions">ProcessExecutionOptions</a><span>)</span><span>: </span><a class="type-ref" href="#ProcessExecution">ProcessExecution</a></span>
<div class="details collapse" id="details-2165">
<div class="comment"><p>Creates a process execution.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">process</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The process to start.</p>
</div></td></tr>
<tr><td><span class="ident">options</span><span>?</span><span>: </span><a class="type-ref" href="#ProcessExecutionOptions">ProcessExecutionOptions</a></td><td><div class="comment"><p>Optional options for the started process.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProcessExecution">ProcessExecution</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="ProcessExecution"></a><span class="code-item" id=2163>ProcessExecution</span> (cont. 1)

<a name="ProcessExecution.ProcessExecution"></a><span class="ts" id=2168 data-target="#details-2168" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">ProcessExecution</span><span>(</span><span class="ident">process</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">args</span><span>: </span><span class="type-intrinsic">string</span>[], <span class="ident">options</span><span>?</span><span>: </span><a class="type-ref" href="#ProcessExecutionOptions">ProcessExecutionOptions</a><span>)</span><span>: </span><a class="type-ref" href="#ProcessExecution">ProcessExecution</a></span>
<div class="details collapse" id="details-2168">
<div class="comment"><p>Creates a process execution.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">process</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The process to start.</p>
</div></td></tr>
<tr><td><span class="ident">args</span><span>: </span><span class="type-intrinsic">string</span>[]</td><td><div class="comment"><p>Arguments to be passed to the process.</p>
</div></td></tr>
<tr><td><span class="ident">options</span><span>?</span><span>: </span><a class="type-ref" href="#ProcessExecutionOptions">ProcessExecutionOptions</a></td><td><div class="comment"><p>Optional options for the started process.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProcessExecution">ProcessExecution</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties
