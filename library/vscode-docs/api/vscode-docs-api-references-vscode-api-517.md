---
title: "VS Code API: <a name=\"ShellExecutionOptions\"></a><span class=\"code-item\" id=2182>ShellExecutionOptions</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"ShellExecutionOptions\"></a><span class=\"code-item\" id=2182>ShellExecutionOptions</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-516.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-518.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="ShellExecutionOptions"></a><span class="code-item" id=2182>ShellExecutionOptions</span> (cont. 1).

## <a name="ShellExecutionOptions"></a><span class="code-item" id=2182>ShellExecutionOptions</span> (cont. 1)

<a name="ShellExecutionOptions.shellArgs"></a><span class="ts" id=2184 data-target="#details-2184" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">shellArgs</span><span>?</span><span>: </span><span class="type-intrinsic">string</span>[]</span>
<div class="details collapse" id="details-2184">
<div class="comment"><p>The arguments to be passed to the shell executable used to run the task. Most shells
require special arguments to execute a command. For  example <code>bash</code> requires the <code>-c</code>
argument to execute a command, <code>PowerShell</code> requires <code>-Command</code> and <code>cmd</code> requires both
<code>/d</code> and <code>/c</code>.</p>
</div>
</div>

<a name="ShellExecutionOptions.shellQuoting"></a><span class="ts" id=2185 data-target="#details-2185" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">shellQuoting</span><span>?</span><span>: </span><a class="type-ref" href="#ShellQuotingOptions">ShellQuotingOptions</a></span>
<div class="details collapse" id="details-2185">
<div class="comment"><p>The shell quotes supported by this shell.</p>
</div>
</div>

## <a name="ShellQuotedString"></a><span class="code-item" id=2195>ShellQuotedString</span>

<div class="comment"><p>A string that will be quoted depending on the used shell.</p>
</div>

#### Properties

<a name="ShellQuotedString.quoting"></a><span class="ts" id=2197 data-target="#details-2197" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">quoting</span><span>: </span><a class="type-ref" href="#ShellQuoting">ShellQuoting</a></span>
<div class="details collapse" id="details-2197">
<div class="comment"><p>The quoting style to use.</p>
</div>
</div>

<a name="ShellQuotedString.value"></a><span class="ts" id=2196 data-target="#details-2196" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-2196">
<div class="comment"><p>The actual string value.</p>
</div>
</div>

## <a name="ShellQuoting"></a><span class="code-item" id=2191>ShellQuoting</span>

<div class="comment"><p>Defines how an argument should be quoted if it contains
spaces or unsupported characters.</p>
</div>

#### Enumeration Members

<a name="ShellQuoting.Escape"></a><span class="ts" id=2192 data-target="#details-2192" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Escape</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-2192">
<div class="comment"><p>Character escaping should be used. This for example
uses \ on bash and ` on PowerShell.</p>
</div>
</div>

<a name="ShellQuoting.Strong"></a><span class="ts" id=2193 data-target="#details-2193" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Strong</span><span>: </span><span class="type-literal">2</span></span>
<div class="details collapse" id="details-2193">
<div class="comment"><p>Strong string quoting should be used. This for example
uses &quot; for Windows cmd and &#39; for bash and PowerShell.
Strong quoting treats arguments as literal strings.
Under PowerShell echo &#39;The value is $(2 * 3)&#39; will
print <code>The value is $(2 * 3)</code></p>
</div>
</div>

<a name="ShellQuoting.Weak"></a><span class="ts" id=2194 data-target="#details-2194" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Weak</span><span>: </span><span class="type-literal">3</span></span>
<div class="details collapse" id="details-2194">
<div class="comment"><p>Weak string quoting should be used. This for example
uses &quot; for Windows cmd, bash and PowerShell. Weak quoting
still performs some kind of evaluation inside the quoted
string.  Under PowerShell echo &quot;The value is $(2 * 3)&quot;
will print <code>The value is 6</code></p>
</div>
</div>
