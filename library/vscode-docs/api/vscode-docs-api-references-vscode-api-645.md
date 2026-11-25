---
title: "VS Code API: <a name=\"TextEditorEdit\"></a><span class=\"code-item\" id=376>TextEditorEdit</span> (cont. 3)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TextEditorEdit\"></a><span class=\"code-item\" id=376>TextEditorEdit</span> (cont. 3)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-644.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-646.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TextEditorEdit"></a><span class="code-item" id=376>TextEditorEdit</span> (cont. 3).

## <a name="TextEditorEdit"></a><span class="code-item" id=376>TextEditorEdit</span> (cont. 3)

<a name="TextEditorEdit.setEndOfLine"></a><span class="ts" id=389 data-target="#details-389" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">setEndOfLine</span><span>(</span><span class="ident">endOfLine</span><span>: </span><a class="type-ref" href="#EndOfLine">EndOfLine</a><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-389">
<div class="comment"><p>Set the end of line sequence.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">endOfLine</span><span>: </span><a class="type-ref" href="#EndOfLine">EndOfLine</a></td><td><div class="comment"><p>The new end of line for the <a href="#TextDocument">document</a>.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="TextEditorLineNumbersStyle"></a><span class="code-item" id=192>TextEditorLineNumbersStyle</span>

<div class="comment"><p>Rendering style of the line numbers.</p>
</div>

#### Enumeration Members

<a name="TextEditorLineNumbersStyle.Off"></a><span class="ts" id=193 data-target="#details-193" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Off</span><span>: </span><span class="type-literal">0</span></span>
<div class="details collapse" id="details-193">
<div class="comment"><p>Do not render the line numbers.</p>
</div>
</div>

<a name="TextEditorLineNumbersStyle.On"></a><span class="ts" id=194 data-target="#details-194" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">On</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-194">
<div class="comment"><p>Render the line numbers.</p>
</div>
</div>

<a name="TextEditorLineNumbersStyle.Relative"></a><span class="ts" id=195 data-target="#details-195" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Relative</span><span>: </span><span class="type-literal">2</span></span>
<div class="details collapse" id="details-195">
<div class="comment"><p>Render the line numbers with values relative to the primary cursor location.</p>
</div>
</div>

<a name="TextEditorLineNumbersStyle.Interval"></a><span class="ts" id=196 data-target="#details-196" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Interval</span><span>: </span><span class="type-literal">3</span></span>
<div class="details collapse" id="details-196">
<div class="comment"><p>Render the line numbers on every 10th line number.</p>
</div>
</div>
