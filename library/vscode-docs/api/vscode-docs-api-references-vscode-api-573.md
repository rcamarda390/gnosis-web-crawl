---
title: "VS Code API: <a name=\"Terminal\"></a><span class=\"code-item\" id=1935>Terminal</span> (cont. 6)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"Terminal\"></a><span class=\"code-item\" id=1935>Terminal</span> (cont. 6)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-572.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-574.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="Terminal"></a><span class="code-item" id=1935>Terminal</span> (cont. 6).

## <a name="Terminal"></a><span class="code-item" id=1935>Terminal</span> (cont. 6)

<a name="Terminal.sendText"></a><span class="ts" id=1943 data-target="#details-1943" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">sendText</span><span>(</span><span class="ident">text</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">shouldExecute</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-1943">
<div class="comment"><p>Send text to the terminal. The text is written to the stdin of the underlying pty process
(shell) of the terminal.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">text</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The text to send.</p>
</div></td></tr>
<tr><td><span class="ident">shouldExecute</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></td><td><div class="comment"><p>Indicates that the text being sent should be executed rather than just inserted in the terminal.
The character(s) added are <code>\n</code> or <code>\r\n</code>, depending on the platform. This defaults to <code>true</code>.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="Terminal"></a><span class="code-item" id=1935>Terminal</span> (cont. 7)

<a name="Terminal.show"></a><span class="ts" id=1947 data-target="#details-1947" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">show</span><span>(</span><span class="ident">preserveFocus</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-1947">
<div class="comment"><p>Show the terminal panel and reveal this terminal in the UI.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">preserveFocus</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></td><td><div class="comment"><p>When <code>true</code> the terminal will not take focus.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="TerminalDimensions"></a><span class="code-item" id=3081>TerminalDimensions</span>

<div class="comment"><p>Represents the dimensions of a terminal.</p>
</div>

#### Properties

<a name="TerminalDimensions.columns"></a><span class="ts" id=3082 data-target="#details-3082" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">columns</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-3082">
<div class="comment"><p>The number of columns in the terminal.</p>
</div>
</div>

<a name="TerminalDimensions.rows"></a><span class="ts" id=3083 data-target="#details-3083" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">rows</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-3083">
<div class="comment"><p>The number of rows in the terminal.</p>
</div>
</div>
