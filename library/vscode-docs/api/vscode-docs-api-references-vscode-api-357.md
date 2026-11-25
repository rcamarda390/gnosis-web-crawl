---
title: "VS Code API: <a name=\"InputBoxOptions\"></a><span class=\"code-item\" id=562>InputBoxOptions</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"InputBoxOptions\"></a><span class=\"code-item\" id=562>InputBoxOptions</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-356.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-358.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="InputBoxOptions"></a><span class="code-item" id=562>InputBoxOptions</span> (cont. 1).

## <a name="InputBoxOptions"></a><span class="code-item" id=562>InputBoxOptions</span> (cont. 1)

<a name="InputBoxOptions.title"></a><span class="ts" id=563 data-target="#details-563" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">title</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-563">
<div class="comment"><p>An optional string that represents the title of the input box.</p>
</div>
</div>

<a name="InputBoxOptions.value"></a><span class="ts" id=564 data-target="#details-564" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">value</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-564">
<div class="comment"><p>The value to pre-fill in the input box.</p>
</div>
</div>

<a name="InputBoxOptions.valueSelection"></a><span class="ts" id=565 data-target="#details-565" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">valueSelection</span><span>?</span><span>: </span>[<span class="type-intrinsic">number</span>, <span class="type-intrinsic">number</span>]</span>
<div class="details collapse" id="details-565">
<div class="comment"><p>Selection of the pre-filled <a href="#InputBoxOptions.value">value</a>. Defined as tuple of two number where the
first is the inclusive start index and the second the exclusive end index. When <code>undefined</code> the whole
pre-filled value will be selected, when empty (start equals end) only the cursor will be set,
otherwise the defined range will be selected.</p>
</div>
</div>

#### Methods

## <a name="InputBoxOptions"></a><span class="code-item" id=562>InputBoxOptions</span> (cont. 2)

<a name="InputBoxOptions.validateInput"></a><span class="ts" id=571 data-target="#details-571" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">validateInput</span><span>(</span><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#InputBoxValidationMessage">InputBoxValidationMessage</a> &#124; <span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#InputBoxValidationMessage">InputBoxValidationMessage</a>&gt;</span>
<div class="details collapse" id="details-571">
<div class="comment"><p>An optional function that will be called to validate input and to give a hint
to the user.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The current value of the input box.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#InputBoxValidationMessage">InputBoxValidationMessage</a> &#124; <span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#InputBoxValidationMessage">InputBoxValidationMessage</a>&gt;</td><td><div class="comment"><p>Either a human-readable string which is presented as an error message or an <a href="#InputBoxValidationMessage">InputBoxValidationMessage</a>
 which can provide a specific message severity. Return <code>undefined</code>, <code>null</code>, or the empty string when &#39;value&#39; is valid.</p>
</div></td></tr>
</table>
</div>
</div>
