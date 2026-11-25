---
title: "VS Code API: <a name=\"TerminalShellExecutionStartEvent\"></a><span class=\"code-item\" id=1988>TerminalShellExecutionStartE"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TerminalShellExecutionStartEvent\"></a><span class=\"code-item\" id=1988>TerminalShellExecutionStartE."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-589.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-591.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TerminalShellExecutionStartEvent"></a><span class="code-item" id=1988>TerminalShellExecutionStartE.

## <a name="TerminalShellExecutionStartEvent"></a><span class="code-item" id=1988>TerminalShellExecutionStartEvent</span>

<div class="comment"><p>An event signalling that an execution has started in a terminal.</p>
</div>

#### Properties

<a name="TerminalShellExecutionStartEvent.execution"></a><span class="ts" id=1991 data-target="#details-1991" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">execution</span><span>: </span><a class="type-ref" href="#TerminalShellExecution">TerminalShellExecution</a></span>
<div class="details collapse" id="details-1991">
<div class="comment"><p>The terminal shell execution that has ended.</p>
</div>
</div>

<a name="TerminalShellExecutionStartEvent.shellIntegration"></a><span class="ts" id=1990 data-target="#details-1990" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">shellIntegration</span><span>: </span><a class="type-ref" href="#TerminalShellIntegration">TerminalShellIntegration</a></span>
<div class="details collapse" id="details-1990">
<div class="comment"><p>The shell integration object.</p>
</div>
</div>

<a name="TerminalShellExecutionStartEvent.terminal"></a><span class="ts" id=1989 data-target="#details-1989" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">terminal</span><span>: </span><a class="type-ref" href="#Terminal">Terminal</a></span>
<div class="details collapse" id="details-1989">
<div class="comment"><p>The terminal that shell integration has been activated in.</p>
</div>
</div>

## <a name="TerminalShellIntegration"></a><span class="code-item" id=1964>TerminalShellIntegration</span>

<div class="comment"><p><a href="https://code.visualstudio.com/docs/terminal/shell-integration">Shell integration</a>-powered capabilities owned by a terminal.</p>
</div>

#### Properties

<a name="TerminalShellIntegration.cwd"></a><span class="ts" id=1965 data-target="#details-1965" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">cwd</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></span>
<div class="details collapse" id="details-1965">
<div class="comment"><p>The current working directory of the terminal. This <a href="#Uri">Uri</a> may represent a file on
another machine (eg. ssh into another machine). This requires the shell integration to
support working directory reporting.</p>
</div>
</div>

#### Methods
