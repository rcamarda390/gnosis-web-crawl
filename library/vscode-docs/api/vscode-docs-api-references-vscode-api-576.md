---
title: "VS Code API: <a name=\"TerminalLink\"></a><span class=\"code-item\" id=2009>TerminalLink</span> (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TerminalLink\"></a><span class=\"code-item\" id=2009>TerminalLink</span> (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-575.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-577.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TerminalLink"></a><span class="code-item" id=2009>TerminalLink</span> (cont. 2).

## <a name="TerminalLink"></a><span class="code-item" id=2009>TerminalLink</span> (cont. 2)

<a name="TerminalLink.length"></a><span class="ts" id=2016 data-target="#details-2016" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">length</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-2016">
<div class="comment"><p>The length of the link on <a href="#TerminalLinkContext.line">TerminalLinkContext.line</a>.</p>
</div>
</div>

<a name="TerminalLink.startIndex"></a><span class="ts" id=2015 data-target="#details-2015" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">startIndex</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-2015">
<div class="comment"><p>The start index of the link on <a href="#TerminalLinkContext.line">TerminalLinkContext.line</a>.</p>
</div>
</div>

<a name="TerminalLink.tooltip"></a><span class="ts" id=2017 data-target="#details-2017" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">tooltip</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-2017">
<div class="comment"><p>The tooltip text when you hover over this link.</p>
<p>If a tooltip is provided, is will be displayed in a string that includes instructions on
how to trigger the link, such as <code>{0} (ctrl + click)</code>. The specific instructions vary
depending on OS, user settings, and localization.</p>
</div>
</div>

## <a name="TerminalLinkContext"></a><span class="code-item" id=1997>TerminalLinkContext</span>

<div class="comment"><p>Provides information on a line in a terminal in order to provide links for it.</p>
</div>

#### Properties

<a name="TerminalLinkContext.line"></a><span class="ts" id=1998 data-target="#details-1998" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">line</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-1998">
<div class="comment"><p>This is the text from the unwrapped line in the terminal.</p>
</div>
</div>

<a name="TerminalLinkContext.terminal"></a><span class="ts" id=1999 data-target="#details-1999" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">terminal</span><span>: </span><a class="type-ref" href="#Terminal">Terminal</a></span>
<div class="details collapse" id="details-1999">
<div class="comment"><p>The terminal the link belongs to.</p>
</div>
</div>

## <a name="TerminalLinkProvider"></a><span class="code-item" id=2000>TerminalLinkProvider&lt;T&gt;</span>

<div class="comment"><p>A provider that enables detection and handling of links within terminals.</p>
</div>

#### Methods

<a name="TerminalLinkProvider.handleTerminalLink"></a><span class="ts" id=2007 data-target="#details-2007" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">handleTerminalLink</span><span>(</span><span class="ident">link</span><span>: </span><span class="type-ref">T</span><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-2007">
<div class="comment"><p>Handle an activated terminal link.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">link</span><span>: </span><span class="type-ref">T</span></td><td><div class="comment"><p>The link to handle.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<span class="type-intrinsic">void</span>&gt;</td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
