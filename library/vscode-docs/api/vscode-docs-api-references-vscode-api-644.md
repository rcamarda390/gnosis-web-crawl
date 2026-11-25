---
title: "VS Code API: <a name=\"TextEditorEdit\"></a><span class=\"code-item\" id=376>TextEditorEdit</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TextEditorEdit\"></a><span class=\"code-item\" id=376>TextEditorEdit</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-643.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-645.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TextEditorEdit"></a><span class="code-item" id=376>TextEditorEdit</span> (cont. 1).

## <a name="TextEditorEdit"></a><span class="code-item" id=376>TextEditorEdit</span> (cont. 1)

<a name="TextEditorEdit.insert"></a><span class="ts" id=382 data-target="#details-382" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">insert</span><span>(</span><span class="ident">location</span><span>: </span><a class="type-ref" href="#Position">Position</a>, <span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-382">
<div class="comment"><p>Insert text at a location.
You can use <code>\r\n</code> or <code>\n</code> in <code>value</code> and they will be normalized to the current <a href="#TextDocument">document</a>.
Although the equivalent text edit can be made with <a href="#TextEditorEdit.replace">replace</a>, <code>insert</code> will produce a different resulting selection (it will get moved).</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">location</span><span>: </span><a class="type-ref" href="#Position">Position</a></td><td><div class="comment"><p>The position where the new text should be inserted.</p>
</div></td></tr>
<tr><td><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The new text this operation should insert.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="TextEditorEdit"></a><span class="code-item" id=376>TextEditorEdit</span> (cont. 2)

<a name="TextEditorEdit.replace"></a><span class="ts" id=378 data-target="#details-378" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">replace</span><span>(</span><span class="ident">location</span><span>: </span><a class="type-ref" href="#Range">Range</a> &#124; <a class="type-ref" href="#Position">Position</a> &#124; <a class="type-ref" href="#Selection">Selection</a>, <span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-378">
<div class="comment"><p>Replace a certain text region with a new value.
You can use <code>\r\n</code> or <code>\n</code> in <code>value</code> and they will be normalized to the current <a href="#TextDocument">document</a>.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">location</span><span>: </span><a class="type-ref" href="#Range">Range</a> &#124; <a class="type-ref" href="#Position">Position</a> &#124; <a class="type-ref" href="#Selection">Selection</a></td><td><div class="comment"><p>The range this operation should remove.</p>
</div></td></tr>
<tr><td><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The new text this operation should insert after removing <code>location</code>.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
