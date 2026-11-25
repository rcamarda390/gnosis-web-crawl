---
title: "VS Code API: <a name=\"NotebookCellStatusBarItem\"></a><span class=\"code-item\" id=3972>NotebookCellStatusBarItem</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"NotebookCellStatusBarItem\"></a><span class=\"code-item\" id=3972>NotebookCellStatusBarItem</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-423.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-425.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="NotebookCellStatusBarItem"></a><span class="code-item" id=3972>NotebookCellStatusBarItem</span>.

## <a name="NotebookCellStatusBarItem"></a><span class="code-item" id=3972>NotebookCellStatusBarItem</span>

<div class="comment"><p>A contribution to a cell&#39;s status bar</p>
</div>

#### Constructors

<a name="NotebookCellStatusBarItem.NotebookCellStatusBarItem"></a><span class="ts" id=3974 data-target="#details-3974" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">NotebookCellStatusBarItem</span><span>(</span><span class="ident">text</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">alignment</span><span>: </span><a class="type-ref" href="#NotebookCellStatusBarAlignment">NotebookCellStatusBarAlignment</a><span>)</span><span>: </span><a class="type-ref" href="#NotebookCellStatusBarItem">NotebookCellStatusBarItem</a></span>
<div class="details collapse" id="details-3974">
<div class="comment"><p>Creates a new NotebookCellStatusBarItem.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">text</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The text to show for the item.</p>
</div></td></tr>
<tr><td><span class="ident">alignment</span><span>: </span><a class="type-ref" href="#NotebookCellStatusBarAlignment">NotebookCellStatusBarAlignment</a></td><td><div class="comment"><p>Whether the item is aligned to the left or right.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#NotebookCellStatusBarItem">NotebookCellStatusBarItem</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

## <a name="NotebookCellStatusBarItem"></a><span class="code-item" id=3972>NotebookCellStatusBarItem</span> (cont. 1)

<a name="NotebookCellStatusBarItem.accessibilityInformation"></a><span class="ts" id=3982 data-target="#details-3982" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">accessibilityInformation</span><span>?</span><span>: </span><a class="type-ref" href="#AccessibilityInformation">AccessibilityInformation</a></span>
<div class="details collapse" id="details-3982">
<div class="comment"><p>Accessibility information used when a screen reader interacts with this item.</p>
</div>
</div>

<a name="NotebookCellStatusBarItem.alignment"></a><span class="ts" id=3978 data-target="#details-3978" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">alignment</span><span>: </span><a class="type-ref" href="#NotebookCellStatusBarAlignment">NotebookCellStatusBarAlignment</a></span>
<div class="details collapse" id="details-3978">
<div class="comment"><p>Whether the item is aligned to the left or right.</p>
</div>
</div>

<a name="NotebookCellStatusBarItem.command"></a><span class="ts" id=3979 data-target="#details-3979" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">command</span><span>?</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#Command">Command</a></span>
<div class="details collapse" id="details-3979">
<div class="comment"><p>An optional <a href="#Command">Command</a> or identifier of a command to run on click.</p>
<p>The command must be <a href="#commands.getCommands">known</a>.</p>
<p>Note that if this is a <a href="#Command">Command</a> object, only the <a href="#Command.command">command</a> and <a href="#Command.arguments">arguments</a>
are used by the editor.</p>
</div>
</div>
