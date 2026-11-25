---
title: "VS Code API: <a name=\"TerminalShellExecutionCommandLineConfidence\"></a><span class=\"code-item\" id=1981>TerminalShellExec"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TerminalShellExecutionCommandLineConfidence\"></a><span class=\"code-item\" id=1981>TerminalShellExec."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-586.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-588.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TerminalShellExecutionCommandLineConfidence"></a><span class="code-item" id=1981>TerminalShellExec.

## <a name="TerminalShellExecutionCommandLineConfidence"></a><span class="code-item" id=1981>TerminalShellExecutionCommandLineConfidence</span> (cont. 1)

<a name="TerminalShellExecutionCommandLineConfidence.High"></a><span class="ts" id=1984 data-target="#details-1984" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">High</span><span>: </span><span class="type-literal">2</span></span>
<div class="details collapse" id="details-1984">
<div class="comment"><p>The command line value confidence is high. This means that the value was explicitly sent
from the shell integration script or the command was executed via the
<a href="#TerminalShellIntegration.executeCommand">TerminalShellIntegration.executeCommand</a> API.</p>
</div>
</div>

## <a name="TerminalShellExecutionEndEvent"></a><span class="code-item" id=1992>TerminalShellExecutionEndEvent</span>

<div class="comment"><p>An event signalling that an execution has ended in a terminal.</p>
</div>

#### Properties

<a name="TerminalShellExecutionEndEvent.execution"></a><span class="ts" id=1995 data-target="#details-1995" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">execution</span><span>: </span><a class="type-ref" href="#TerminalShellExecution">TerminalShellExecution</a></span>
<div class="details collapse" id="details-1995">
<div class="comment"><p>The terminal shell execution that has ended.</p>
</div>
</div>

## <a name="TerminalShellExecutionEndEvent"></a><span class="code-item" id=1992>TerminalShellExecutionEndEvent</span> (cont. 1)

<a name="TerminalShellExecutionEndEvent.exitCode"></a><span class="ts" id=1996 data-target="#details-1996" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">exitCode</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-1996">
<div class="comment"><p>The exit code reported by the shell.</p>
<p>When this is <code>undefined</code> it can mean several things:</p>
<ul>
<li>The shell either did not report an exit  code (ie. the shell integration script is
misbehaving)</li>
<li>The shell reported a command started before the command finished (eg. a sub-shell was
opened).</li>
<li>The user canceled the command via ctrl+c.</li>
<li>The user pressed enter when there was no input.</li>
</ul>
<p>Generally this should not happen. Depending on the use case, it may be best to treat this
as a failure.</p>
<p><strong>Example</strong></p>
<pre class="shiki" data-lang="ts" shiki-themes dark-plus light-plus" style="--shiki-dark:#D4D4D4;--shiki-light:#000000;--shiki-dark-bg:#1E1E1E;--shiki-light-bg:#FFFFFF" tabindex="0"><code><span class="line"><span style="--shiki-dark:#569CD6;--shiki-light:#0000FF">const</span><span style="--shiki-dark:#4FC1FF;--shiki-light:#0070C1"> execution</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> = </span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">shellIntegration</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26">executeCommand</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">({</span></span>
<span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">  command:</span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515"> 'echo'</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">,</span></span>
