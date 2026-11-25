---
title: "VS Code API: <a name=\"Clipboard\"></a><span class=\"code-item\" id=2566>Clipboard</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"Clipboard\"></a><span class=\"code-item\" id=2566>Clipboard</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-162.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-164.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="Clipboard"></a><span class="code-item" id=2566>Clipboard</span>.

## <a name="Clipboard"></a><span class="code-item" id=2566>Clipboard</span>

<div class="comment"><p>The clipboard provides read and write access to the system&#39;s clipboard.</p>
</div>

#### Methods

<a name="Clipboard.readText"></a><span class="ts" id=2568 data-target="#details-2568" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">readText</span><span>(</span><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">string</span>&gt;</span>
<div class="details collapse" id="details-2568">
<div class="comment"><p>Read the current clipboard contents as text.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">string</span>&gt;</td><td><div class="comment"><p>A thenable that resolves to a string.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="Clipboard"></a><span class="code-item" id=2566>Clipboard</span> (cont. 1)

<a name="Clipboard.writeText"></a><span class="ts" id=2570 data-target="#details-2570" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">writeText</span><span>(</span><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-2570">
<div class="comment"><p>Writes text into the clipboard.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"></div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</td><td><div class="comment"><p>A thenable that resolves when writing happened.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="CodeAction"></a><span class="code-item" id=622>CodeAction</span>

<div class="comment"><p>A code action represents a change that can be performed in code, e.g. to fix a problem or
to refactor code.</p>
<p>A CodeAction must set either <a href="#CodeAction.edit">edit</a> and/or a <a href="#CodeAction.command">command</a>. If both are supplied, the <code>edit</code> is applied first, then the command is executed.</p>
</div>

#### Constructors

<a name="CodeAction.CodeAction"></a><span class="ts" id=624 data-target="#details-624" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">CodeAction</span><span>(</span><span class="ident">title</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">kind</span><span>?</span><span>: </span><a class="type-ref" href="#CodeActionKind">CodeActionKind</a><span>)</span><span>: </span><a class="type-ref" href="#CodeAction">CodeAction</a></span>
<div class="details collapse" id="details-624">
<div class="comment"><p>Creates a new code action.</p>
<p>A code action must have at least a <a href="#CodeAction.title">title</a> and <a href="#CodeAction.edit">edits</a>
and/or a <a href="#CodeAction.command">command</a>.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">title</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The title of the code action.</p>
</div></td></tr>
<tr><td><span class="ident">kind</span><span>?</span><span>: </span><a class="type-ref" href="#CodeActionKind">CodeActionKind</a></td><td><div class="comment"><p>The kind of the code action.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#CodeAction">CodeAction</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties
