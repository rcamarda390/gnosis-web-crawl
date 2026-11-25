---
title: "VS Code API: <a name=\"TerminalShellExecutionCommandLine\"></a><span class=\"code-item\" id=1977>TerminalShellExecutionComma"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TerminalShellExecutionCommandLine\"></a><span class=\"code-item\" id=1977>TerminalShellExecutionComma."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-585.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-587.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TerminalShellExecutionCommandLine"></a><span class="code-item" id=1977>TerminalShellExecutionComma.

## <a name="TerminalShellExecutionCommandLine"></a><span class="code-item" id=1977>TerminalShellExecutionCommandLine</span>

<div class="comment"><p>A command line that was executed in a terminal.</p>
</div>

#### Properties

<a name="TerminalShellExecutionCommandLine.confidence"></a><span class="ts" id=1980 data-target="#details-1980" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">confidence</span><span>: </span><a class="type-ref" href="#TerminalShellExecutionCommandLineConfidence">TerminalShellExecutionCommandLineConfidence</a></span>
<div class="details collapse" id="details-1980">
<div class="comment"><p>The confidence of the command line value which is determined by how the value was
obtained. This depends upon the implementation of the shell integration script.</p>
</div>
</div>

<a name="TerminalShellExecutionCommandLine.isTrusted"></a><span class="ts" id=1979 data-target="#details-1979" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">isTrusted</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-1979">
<div class="comment"><p>Whether the command line value came from a trusted source and is therefore safe to
execute without user additional confirmation, such as a notification that asks &quot;Do you
want to execute (command)?&quot;. This verification is likely only needed if you are going to
execute the command again.</p>
<p>This is <code>true</code> only when the command line was reported explicitly by the shell
integration script (ie. <a href="#TerminalShellExecutionCommandLineConfidence.High">high confidence</a>)
and it used a nonce for verification.</p>
</div>
</div>

## <a name="TerminalShellExecutionCommandLine"></a><span class="code-item" id=1977>TerminalShellExecutionCommandLine</span> (cont. 1)

<a name="TerminalShellExecutionCommandLine.value"></a><span class="ts" id=1978 data-target="#details-1978" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-1978">
<div class="comment"><p>The full command line that was executed, including both the command and its arguments.</p>
</div>
</div>

## <a name="TerminalShellExecutionCommandLineConfidence"></a><span class="code-item" id=1981>TerminalShellExecutionCommandLineConfidence</span>

<div class="comment"><p>The confidence of a <a href="#TerminalShellExecutionCommandLine">TerminalShellExecutionCommandLine</a> value.</p>
</div>

#### Enumeration Members

<a name="TerminalShellExecutionCommandLineConfidence.Low"></a><span class="ts" id=1982 data-target="#details-1982" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Low</span><span>: </span><span class="type-literal">0</span></span>
<div class="details collapse" id="details-1982">
<div class="comment"><p>The command line value confidence is low. This means that the value was read from the
terminal buffer using markers reported by the shell integration script. Additionally one
of the following conditions will be met:</p>
<ul>
<li>The command started on the very left-most column which is unusual, or</li>
<li>The command is multi-line which is more difficult to accurately detect due to line
continuation characters and right prompts.</li>
<li>Command line markers were not reported by the shell integration script.</li>
</ul>
</div>
</div>

<a name="TerminalShellExecutionCommandLineConfidence.Medium"></a><span class="ts" id=1983 data-target="#details-1983" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Medium</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-1983">
<div class="comment"><p>The command line value confidence is medium. This means that the value was read from the
terminal buffer using markers reported by the shell integration script. The command is
single-line and does not start on the very left-most column (which is unusual).</p>
</div>
</div>
