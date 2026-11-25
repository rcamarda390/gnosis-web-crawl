---
title: "VS Code API: <a name=\"Terminal\"></a><span class=\"code-item\" id=1935>Terminal</span> (cont. 4)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"Terminal\"></a><span class=\"code-item\" id=1935>Terminal</span> (cont. 4)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-571.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-573.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="Terminal"></a><span class="code-item" id=1935>Terminal</span> (cont. 4).

## <a name="Terminal"></a><span class="code-item" id=1935>Terminal</span> (cont. 4)

<a name="Terminal.shellIntegration"></a><span class="ts" id=1941 data-target="#details-1941" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">shellIntegration</span><span>: </span><a class="type-ref" href="#TerminalShellIntegration">TerminalShellIntegration</a></span>
<div class="details collapse" id="details-1941">
<div class="comment"><p>An object that contains <a href="https://code.visualstudio.com/docs/terminal/shell-integration">shell integration</a>-powered
features for the terminal. This will always be <code>undefined</code> immediately after the terminal
is created. Listen to <a href="#window.onDidChangeTerminalShellIntegration">window.onDidChangeTerminalShellIntegration</a> to be notified
when shell integration is activated for a terminal.</p>
<p>Note that this object may remain undefined if shell integration never activates. For
example Command Prompt does not support shell integration and a user&#39;s shell setup could
conflict with the automatic shell integration activation.</p>
</div>
</div>

<a name="Terminal.state"></a><span class="ts" id=1940 data-target="#details-1940" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">state</span><span>: </span><a class="type-ref" href="#TerminalState">TerminalState</a></span>
<div class="details collapse" id="details-1940">
<div class="comment"><p>The current state of the <a href="#Terminal">Terminal</a>.</p>
</div>
</div>

#### Methods

## <a name="Terminal"></a><span class="code-item" id=1935>Terminal</span> (cont. 5)

<a name="Terminal.dispose"></a><span class="ts" id=1952 data-target="#details-1952" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">dispose</span><span>(</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-1952">
<div class="comment"><p>Dispose and free associated resources.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

<a name="Terminal.hide"></a><span class="ts" id=1950 data-target="#details-1950" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">hide</span><span>(</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-1950">
<div class="comment"><p>Hide the terminal panel if this terminal is currently showing.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
