---
title: "VS Code API: <a name=\"TerminalExitStatus\"></a><span class=\"code-item\" id=3084>TerminalExitStatus</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TerminalExitStatus\"></a><span class=\"code-item\" id=3084>TerminalExitStatus</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-574.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-576.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TerminalExitStatus"></a><span class="code-item" id=3084>TerminalExitStatus</span>.

## <a name="TerminalExitStatus"></a><span class="code-item" id=3084>TerminalExitStatus</span>

<div class="comment"><p>Represents how a terminal exited.</p>
</div>

#### Properties

<a name="TerminalExitStatus.code"></a><span class="ts" id=3085 data-target="#details-3085" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">code</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-3085">
<div class="comment"><p>The exit code that a terminal exited with, it can have the following values:</p>
<ul>
<li>Zero: the terminal process or custom execution succeeded.</li>
<li>Non-zero: the terminal process or custom execution failed.</li>
<li><code>undefined</code>: the user forcibly closed the terminal or a custom execution exited
without providing an exit code.</li>
</ul>
</div>
</div>

<a name="TerminalExitStatus.reason"></a><span class="ts" id=3086 data-target="#details-3086" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">reason</span><span>: </span><a class="type-ref" href="#TerminalExitReason">TerminalExitReason</a></span>
<div class="details collapse" id="details-3086">
<div class="comment"><p>The reason that triggered the exit of a terminal.</p>
</div>
</div>

## <a name="TerminalLink"></a><span class="code-item" id=2009>TerminalLink</span>

<div class="comment"><p>A link on a terminal line.</p>
</div>

#### Constructors

## <a name="TerminalLink"></a><span class="code-item" id=2009>TerminalLink</span> (cont. 1)

<a name="TerminalLink.TerminalLink"></a><span class="ts" id=2011 data-target="#details-2011" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">TerminalLink</span><span>(</span><span class="ident">startIndex</span><span>: </span><span class="type-intrinsic">number</span>, <span class="ident">length</span><span>: </span><span class="type-intrinsic">number</span>, <span class="ident">tooltip</span><span>?</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#TerminalLink">TerminalLink</a></span>
<div class="details collapse" id="details-2011">
<div class="comment"><p>Creates a new terminal link.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">startIndex</span><span>: </span><span class="type-intrinsic">number</span></td><td><div class="comment"><p>The start index of the link on <a href="#TerminalLinkContext.line">TerminalLinkContext.line</a>.</p>
</div></td></tr>
<tr><td><span class="ident">length</span><span>: </span><span class="type-intrinsic">number</span></td><td><div class="comment"><p>The length of the link on <a href="#TerminalLinkContext.line">TerminalLinkContext.line</a>.</p>
</div></td></tr>
<tr><td><span class="ident">tooltip</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The tooltip text when you hover over this link.</p>
<p>If a tooltip is provided, is will be displayed in a string that includes instructions on
how to trigger the link, such as <code>{0} (ctrl + click)</code>. The specific instructions vary
depending on OS, user settings, and localization.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#TerminalLink">TerminalLink</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties
