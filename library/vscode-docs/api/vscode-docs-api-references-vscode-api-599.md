---
title: "VS Code API: <a name=\"TerminalShellIntegrationChangeEvent\"></a><span class=\"code-item\" id=1985>TerminalShellIntegrationC"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TerminalShellIntegrationChangeEvent\"></a><span class=\"code-item\" id=1985>TerminalShellIntegrationC."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-598.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-600.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TerminalShellIntegrationChangeEvent"></a><span class="code-item" id=1985>TerminalShellIntegrationC.

## <a name="TerminalShellIntegrationChangeEvent"></a><span class="code-item" id=1985>TerminalShellIntegrationChangeEvent</span>

<div class="comment"><p>An event signalling that a terminal&#39;s shell integration has changed.</p>
</div>

#### Properties

<a name="TerminalShellIntegrationChangeEvent.shellIntegration"></a><span class="ts" id=1987 data-target="#details-1987" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">shellIntegration</span><span>: </span><a class="type-ref" href="#TerminalShellIntegration">TerminalShellIntegration</a></span>
<div class="details collapse" id="details-1987">
<div class="comment"><p>The shell integration object.</p>
</div>
</div>

<a name="TerminalShellIntegrationChangeEvent.terminal"></a><span class="ts" id=1986 data-target="#details-1986" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">terminal</span><span>: </span><a class="type-ref" href="#Terminal">Terminal</a></span>
<div class="details collapse" id="details-1986">
<div class="comment"><p>The terminal that shell integration has been activated in.</p>
</div>
</div>

## <a name="TerminalSplitLocationOptions"></a><span class="code-item" id=1959>TerminalSplitLocationOptions</span>

<div class="comment"><p>Uses the parent <a href="#Terminal">Terminal</a>&#39;s location for the terminal</p>
</div>

#### Properties

<a name="TerminalSplitLocationOptions.parentTerminal"></a><span class="ts" id=1960 data-target="#details-1960" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">parentTerminal</span><span>: </span><a class="type-ref" href="#Terminal">Terminal</a></span>
<div class="details collapse" id="details-1960">
<div class="comment"><p>The parent terminal to split this terminal beside. This works whether the parent terminal
is in the panel or the editor area.</p>
</div>
</div>

## <a name="TerminalState"></a><span class="code-item" id=1961>TerminalState</span>

<div class="comment"><p>Represents the state of a <a href="#Terminal">Terminal</a>.</p>
</div>

#### Properties

<a name="TerminalState.isInteractedWith"></a><span class="ts" id=1962 data-target="#details-1962" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">isInteractedWith</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-1962">
<div class="comment"><p>Whether the <a href="#Terminal">Terminal</a> has been interacted with. Interaction means that the
terminal has sent data to the process which depending on the terminal&#39;s <em>mode</em>. By
default input is sent when a key is pressed or when a command or extension sends text,
but based on the terminal&#39;s mode it can also happen on:</p>
<ul>
<li>a pointer click event</li>
<li>a pointer scroll event</li>
<li>a pointer move event</li>
<li>terminal focus in/out</li>
</ul>
<p>For more information on events that can send data see &quot;DEC Private Mode Set (DECSET)&quot; on
<a href="https://invisible-island.net/xterm/ctlseqs/ctlseqs.html">https://invisible-island.net/xterm/ctlseqs/ctlseqs.html</a></p>
</div>
</div>
