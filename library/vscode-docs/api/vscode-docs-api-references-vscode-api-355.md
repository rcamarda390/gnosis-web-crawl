---
title: "VS Code API: <a name=\"InputBox\"></a><span class=\"code-item\" id=3235>InputBox</span> (cont. 4)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"InputBox\"></a><span class=\"code-item\" id=3235>InputBox</span> (cont. 4)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-354.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-356.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="InputBox"></a><span class="code-item" id=3235>InputBox</span> (cont. 4).

## <a name="InputBox"></a><span class="code-item" id=3235>InputBox</span> (cont. 4)

<a name="InputBox.totalSteps"></a><span class="ts" id=3248 data-target="#details-3248" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">totalSteps</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-3248">
<div class="comment"><p>An optional total step count for multi-step input flows.</p>
</div>
</div>

<a name="InputBox.validationMessage"></a><span class="ts" id=3245 data-target="#details-3245" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">validationMessage</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#InputBoxValidationMessage">InputBoxValidationMessage</a></span>
<div class="details collapse" id="details-3245">
<div class="comment"><p>An optional validation message indicating a problem with the current input value.</p>
<p>By setting a string, the InputBox will use a default <a href="#InputBoxValidationSeverity">InputBoxValidationSeverity</a> of Error.
Returning <code>undefined</code> clears the validation message.</p>
</div>
</div>

<a name="InputBox.value"></a><span class="ts" id=3236 data-target="#details-3236" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-3236">
<div class="comment"><p>The current input value.</p>
</div>
</div>

## <a name="InputBox"></a><span class="code-item" id=3235>InputBox</span> (cont. 5)

<a name="InputBox.valueSelection"></a><span class="ts" id=3237 data-target="#details-3237" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">valueSelection</span><span>: </span>readonly [<span class="type-intrinsic">number</span>, <span class="type-intrinsic">number</span>]</span>
<div class="details collapse" id="details-3237">
<div class="comment"><p>Selection range in the input value.</p>
<p>Defined as tuple of two numbers where the first is the inclusive start index and the second the
exclusive end index. When <code>undefined</code> the whole pre-filled value will be selected, when empty
(start equals end) only the cursor will be set, otherwise the defined range will be selected.</p>
<p>This property does not get updated when the user types or makes a selection, but it can be updated
by the extension.</p>
</div>
</div>

#### Methods

<a name="InputBox.dispose"></a><span class="ts" id=3258 data-target="#details-3258" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">dispose</span><span>(</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-3258">
<div class="comment"><p>Dispose of this input UI and any associated resources.</p>
<p>If it is still visible, it is first hidden. After this call the input UI is no longer functional
and no additional methods or properties on it should be accessed. Instead a new input UI should
be created.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
