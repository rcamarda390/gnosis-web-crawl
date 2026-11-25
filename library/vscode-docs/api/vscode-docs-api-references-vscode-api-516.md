---
title: "VS Code API: <a name=\"ShellExecution\"></a><span class=\"code-item\" id=2198>ShellExecution</span> (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"ShellExecution\"></a><span class=\"code-item\" id=2198>ShellExecution</span> (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-515.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-517.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="ShellExecution"></a><span class="code-item" id=2198>ShellExecution</span> (cont. 2).

## <a name="ShellExecution"></a><span class="code-item" id=2198>ShellExecution</span> (cont. 2)

<tr><td><span class="ident">options</span><span>?</span><span>: </span><a class="type-ref" href="#ShellExecutionOptions">ShellExecutionOptions</a></td><td><div class="comment"><p>Optional options for the started the shell.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ShellExecution">ShellExecution</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="ShellExecution.args"></a><span class="ts" id=2209 data-target="#details-2209" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">args</span><span>: </span>Array&lt;<span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#ShellQuotedString">ShellQuotedString</a>&gt;</span>
<div class="details collapse" id="details-2209">
<div class="comment"><p>The shell args. Is <code>undefined</code> if created with a full command line.</p>
</div>
</div>

<a name="ShellExecution.command"></a><span class="ts" id=2208 data-target="#details-2208" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">command</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#ShellQuotedString">ShellQuotedString</a></span>
<div class="details collapse" id="details-2208">
<div class="comment"><p>The shell command. Is <code>undefined</code> if created with a full command line.</p>
</div>
</div>

<a name="ShellExecution.commandLine"></a><span class="ts" id=2207 data-target="#details-2207" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">commandLine</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-2207">
<div class="comment"><p>The shell command line. Is <code>undefined</code> if created with a command and arguments.</p>
</div>
</div>

## <a name="ShellExecution"></a><span class="code-item" id=2198>ShellExecution</span> (cont. 3)

<a name="ShellExecution.options"></a><span class="ts" id=2210 data-target="#details-2210" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">options</span><span>?</span><span>: </span><a class="type-ref" href="#ShellExecutionOptions">ShellExecutionOptions</a></span>
<div class="details collapse" id="details-2210">
<div class="comment"><p>The shell options used when the command line is executed in a shell.
Defaults to undefined.</p>
</div>
</div>

## <a name="ShellExecutionOptions"></a><span class="code-item" id=2182>ShellExecutionOptions</span>

<div class="comment"><p>Options for a shell execution</p>
</div>

#### Properties

<a name="ShellExecutionOptions.cwd"></a><span class="ts" id=2186 data-target="#details-2186" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">cwd</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-2186">
<div class="comment"><p>The current working directory of the executed shell.
If omitted the tools current workspace root is used.</p>
</div>
</div>

<a name="ShellExecutionOptions.env"></a><span class="ts" id=2187 data-target="#details-2187" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">env</span><span>?</span><span>: </span></span>
<div class="details collapse" id="details-2187">
<div class="comment"><p>The additional environment of the executed shell. If omitted
the parent process&#39; environment is used. If provided it is merged with
the parent process&#39; environment.</p>
</div>
</div>

<a name="ShellExecutionOptions.executable"></a><span class="ts" id=2183 data-target="#details-2183" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">executable</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-2183">
<div class="comment"><p>The shell executable.</p>
</div>
</div>
