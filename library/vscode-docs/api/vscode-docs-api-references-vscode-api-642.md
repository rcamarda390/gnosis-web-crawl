---
title: "VS Code API: <a name=\"TextEditor\"></a><span class=\"code-item\" id=334>TextEditor</span> (cont. 8)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TextEditor\"></a><span class=\"code-item\" id=334>TextEditor</span> (cont. 8)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-641.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-643.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TextEditor"></a><span class="code-item" id=334>TextEditor</span> (cont. 8).

## <a name="TextEditor"></a><span class="code-item" id=334>TextEditor</span> (cont. 8)

</table>
</div>
</div>

<a name="TextEditor.show"></a><span class="ts" id=369 data-target="#details-369" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">show</span><span>(</span><span class="ident">column</span><span>?</span><span>: </span><a class="type-ref" href="#ViewColumn">ViewColumn</a><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-369">
<div class="comment"><p>Show the text editor.</p>
<ul>
<li><em>deprecated</em> - Use <a href="#window.showTextDocument">window.showTextDocument</a> instead.</li>
</ul>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">column</span><span>?</span><span>: </span><a class="type-ref" href="#ViewColumn">ViewColumn</a></td><td><div class="comment"><p>The <a href="#ViewColumn">column</a> in which to show this editor.
This method shows unexpected behavior and will be removed in the next major update.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="TextEditorCursorStyle"></a><span class="code-item" id=185>TextEditorCursorStyle</span>

<div class="comment"><p>Rendering style of the cursor.</p>
</div>

#### Enumeration Members

<a name="TextEditorCursorStyle.Line"></a><span class="ts" id=186 data-target="#details-186" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Line</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-186">
<div class="comment"><p>Render the cursor as a vertical thick line.</p>
</div>
</div>

<a name="TextEditorCursorStyle.Block"></a><span class="ts" id=187 data-target="#details-187" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Block</span><span>: </span><span class="type-literal">2</span></span>
<div class="details collapse" id="details-187">
<div class="comment"><p>Render the cursor as a block filled.</p>
</div>
</div>

<a name="TextEditorCursorStyle.Underline"></a><span class="ts" id=188 data-target="#details-188" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Underline</span><span>: </span><span class="type-literal">3</span></span>
<div class="details collapse" id="details-188">
<div class="comment"><p>Render the cursor as a thick horizontal line.</p>
</div>
</div>

<a name="TextEditorCursorStyle.LineThin"></a><span class="ts" id=189 data-target="#details-189" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">LineThin</span><span>: </span><span class="type-literal">4</span></span>
<div class="details collapse" id="details-189">
<div class="comment"><p>Render the cursor as a vertical thin line.</p>
</div>
</div>

## <a name="TextEditorCursorStyle"></a><span class="code-item" id=185>TextEditorCursorStyle</span> (cont. 1)

<a name="TextEditorCursorStyle.BlockOutline"></a><span class="ts" id=190 data-target="#details-190" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">BlockOutline</span><span>: </span><span class="type-literal">5</span></span>
<div class="details collapse" id="details-190">
<div class="comment"><p>Render the cursor as a block outlined.</p>
</div>
</div>

<a name="TextEditorCursorStyle.UnderlineThin"></a><span class="ts" id=191 data-target="#details-191" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">UnderlineThin</span><span>: </span><span class="type-literal">6</span></span>
<div class="details collapse" id="details-191">
<div class="comment"><p>Render the cursor as a thin horizontal line.</p>
</div>
</div>
