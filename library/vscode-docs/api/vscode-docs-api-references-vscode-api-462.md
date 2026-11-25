---
title: "VS Code API: <a name=\"ProcessExecution\"></a><span class=\"code-item\" id=2163>ProcessExecution</span> (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"ProcessExecution\"></a><span class=\"code-item\" id=2163>ProcessExecution</span> (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-461.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-463.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="ProcessExecution"></a><span class="code-item" id=2163>ProcessExecution</span> (cont. 2).

## <a name="ProcessExecution"></a><span class="code-item" id=2163>ProcessExecution</span> (cont. 2)

<a name="ProcessExecution.args"></a><span class="ts" id=2173 data-target="#details-2173" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">args</span><span>: </span><span class="type-intrinsic">string</span>[]</span>
<div class="details collapse" id="details-2173">
<div class="comment"><p>The arguments passed to the process. Defaults to an empty array.</p>
</div>
</div>

<a name="ProcessExecution.options"></a><span class="ts" id=2174 data-target="#details-2174" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">options</span><span>?</span><span>: </span><a class="type-ref" href="#ProcessExecutionOptions">ProcessExecutionOptions</a></span>
<div class="details collapse" id="details-2174">
<div class="comment"><p>The process options used when the process is executed.
Defaults to undefined.</p>
</div>
</div>

<a name="ProcessExecution.process"></a><span class="ts" id=2172 data-target="#details-2172" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">process</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-2172">
<div class="comment"><p>The process to be executed.</p>
</div>
</div>

## <a name="ProcessExecutionOptions"></a><span class="code-item" id=2157>ProcessExecutionOptions</span>

<div class="comment"><p>Options for a process execution</p>
</div>

#### Properties

<a name="ProcessExecutionOptions.cwd"></a><span class="ts" id=2158 data-target="#details-2158" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">cwd</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-2158">
<div class="comment"><p>The current working directory of the executed program or shell.
If omitted the tools current workspace root is used.</p>
</div>
</div>

<a name="ProcessExecutionOptions.env"></a><span class="ts" id=2159 data-target="#details-2159" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">env</span><span>?</span><span>: </span></span>
<div class="details collapse" id="details-2159">
<div class="comment"><p>The additional environment of the executed program or shell. If omitted
the parent process&#39; environment is used. If provided it is merged with
the parent process&#39; environment.</p>
</div>
</div>

## <a name="Progress"></a><span class="code-item" id=1930>Progress&lt;T&gt;</span>

<div class="comment"><p>Defines a generalized way of reporting progress updates.</p>
</div>

#### Methods

<a name="Progress.report"></a><span class="ts" id=1933 data-target="#details-1933" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">report</span><span>(</span><span class="ident">value</span><span>: </span><span class="type-ref">T</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-1933">
<div class="comment"><p>Report a progress update.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">value</span><span>: </span><span class="type-ref">T</span></td><td><div class="comment"><p>A progress item, like a message and/or an
report on how much work finished</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
