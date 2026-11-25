---
title: "VS Code API: <a name=\"ShellExecution\"></a><span class=\"code-item\" id=2198>ShellExecution</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"ShellExecution\"></a><span class=\"code-item\" id=2198>ShellExecution</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-514.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-516.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="ShellExecution"></a><span class="code-item" id=2198>ShellExecution</span>.

## <a name="ShellExecution"></a><span class="code-item" id=2198>ShellExecution</span>

<div class="comment"><p>Represents a task execution that happens inside a shell.</p>
</div>

#### Constructors

<a name="ShellExecution.ShellExecution"></a><span class="ts" id=2200 data-target="#details-2200" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">ShellExecution</span><span>(</span><span class="ident">commandLine</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">options</span><span>?</span><span>: </span><a class="type-ref" href="#ShellExecutionOptions">ShellExecutionOptions</a><span>)</span><span>: </span><a class="type-ref" href="#ShellExecution">ShellExecution</a></span>
<div class="details collapse" id="details-2200">
<div class="comment"><p>Creates a shell execution with a full command line.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">commandLine</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The command line to execute.</p>
</div></td></tr>
<tr><td><span class="ident">options</span><span>?</span><span>: </span><a class="type-ref" href="#ShellExecutionOptions">ShellExecutionOptions</a></td><td><div class="comment"><p>Optional options for the started the shell.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ShellExecution">ShellExecution</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="ShellExecution"></a><span class="code-item" id=2198>ShellExecution</span> (cont. 1)

<a name="ShellExecution.ShellExecution"></a><span class="ts" id=2203 data-target="#details-2203" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">ShellExecution</span><span>(</span><span class="ident">command</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#ShellQuotedString">ShellQuotedString</a>, <span class="ident">args</span><span>: </span>Array&lt;<span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#ShellQuotedString">ShellQuotedString</a>&gt;, <span class="ident">options</span><span>?</span><span>: </span><a class="type-ref" href="#ShellExecutionOptions">ShellExecutionOptions</a><span>)</span><span>: </span><a class="type-ref" href="#ShellExecution">ShellExecution</a></span>
<div class="details collapse" id="details-2203">
<div class="comment"><p>Creates a shell execution with a command and arguments. For the real execution the editor will
construct a command line from the command and the arguments. This is subject to interpretation
especially when it comes to quoting. If full control over the command line is needed please
use the constructor that creates a <code>ShellExecution</code> with the full command line.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">command</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#ShellQuotedString">ShellQuotedString</a></td><td><div class="comment"><p>The command to execute.</p>
</div></td></tr>
<tr><td><span class="ident">args</span><span>: </span>Array&lt;<span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#ShellQuotedString">ShellQuotedString</a>&gt;</td><td><div class="comment"><p>The command arguments.</p>
</div></td></tr>
