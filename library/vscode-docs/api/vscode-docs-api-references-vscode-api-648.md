---
title: "VS Code API: <a name=\"TextEditorSelectionChangeEvent\"></a><span class=\"code-item\" id=172>TextEditorSelectionChangeEvent<"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TextEditorSelectionChangeEvent\"></a><span class=\"code-item\" id=172>TextEditorSelectionChangeEvent<."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-647.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-649.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TextEditorSelectionChangeEvent"></a><span class="code-item" id=172>TextEditorSelectionChangeEvent<.

## <a name="TextEditorSelectionChangeEvent"></a><span class="code-item" id=172>TextEditorSelectionChangeEvent</span>

<div class="comment"><p>Represents an event describing the change in a <a href="#TextEditor.selections">text editor&#39;s selections</a>.</p>
</div>

#### Properties

<a name="TextEditorSelectionChangeEvent.kind"></a><span class="ts" id=175 data-target="#details-175" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">kind</span><span>: </span><a class="type-ref" href="#TextEditorSelectionChangeKind">TextEditorSelectionChangeKind</a></span>
<div class="details collapse" id="details-175">
<div class="comment"><p>The <a href="#TextEditorSelectionChangeKind">change kind</a> which has triggered this
event. Can be <code>undefined</code>.</p>
</div>
</div>

<a name="TextEditorSelectionChangeEvent.selections"></a><span class="ts" id=174 data-target="#details-174" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">selections</span><span>: </span>readonly <a class="type-ref" href="#Selection">Selection</a>[]</span>
<div class="details collapse" id="details-174">
<div class="comment"><p>The new value for the <a href="#TextEditor.selections">text editor&#39;s selections</a>.</p>
</div>
</div>

<a name="TextEditorSelectionChangeEvent.textEditor"></a><span class="ts" id=173 data-target="#details-173" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">textEditor</span><span>: </span><a class="type-ref" href="#TextEditor">TextEditor</a></span>
<div class="details collapse" id="details-173">
<div class="comment"><p>The <a href="#TextEditor">text editor</a> for which the selections have changed.</p>
</div>
</div>

## <a name="TextEditorSelectionChangeKind"></a><span class="code-item" id=168>TextEditorSelectionChangeKind</span>

<div class="comment"><p>Represents sources that can cause <a href="#window.onDidChangeTextEditorSelection">selection change events</a>.</p>
</div>

#### Enumeration Members

<a name="TextEditorSelectionChangeKind.Keyboard"></a><span class="ts" id=169 data-target="#details-169" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Keyboard</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-169">
<div class="comment"><p>Selection changed due to typing in the editor.</p>
</div>
</div>

<a name="TextEditorSelectionChangeKind.Mouse"></a><span class="ts" id=170 data-target="#details-170" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Mouse</span><span>: </span><span class="type-literal">2</span></span>
<div class="details collapse" id="details-170">
<div class="comment"><p>Selection change due to clicking in the editor.</p>
</div>
</div>

<a name="TextEditorSelectionChangeKind.Command"></a><span class="ts" id=171 data-target="#details-171" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Command</span><span>: </span><span class="type-literal">3</span></span>
<div class="details collapse" id="details-171">
<div class="comment"><p>Selection changed because a command ran.</p>
</div>
</div>
