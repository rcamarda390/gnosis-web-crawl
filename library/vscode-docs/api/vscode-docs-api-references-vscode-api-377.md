---
title: "VS Code API: <a name=\"LanguageModelDataPart\"></a><span class=\"code-item\" id=5194>LanguageModelDataPart</span> (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"LanguageModelDataPart\"></a><span class=\"code-item\" id=5194>LanguageModelDataPart</span> (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-376.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-378.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="LanguageModelDataPart"></a><span class="code-item" id=5194>LanguageModelDataPart</span> (cont. 2).

## <a name="LanguageModelDataPart"></a><span class="code-item" id=5194>LanguageModelDataPart</span> (cont. 2)

<a name="LanguageModelDataPart.text"></a><span class="ts" id=5204 data-target="#details-5204" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">text</span><span>(</span><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">mime</span><span>?</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#LanguageModelDataPart">LanguageModelDataPart</a></span>
<div class="details collapse" id="details-5204">
<div class="comment"><p>Create a new <a href="#LanguageModelDataPart">LanguageModelDataPart</a> for text.</p>
<p><em>Note</em> that an UTF-8 encoder is used to create bytes for the string.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>Text data</p>
</div></td></tr>
<tr><td><span class="ident">mime</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The MIME type if any. Common values are <code>text/plain</code> and <code>text/markdown</code>.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#LanguageModelDataPart">LanguageModelDataPart</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Constructors

## <a name="LanguageModelDataPart"></a><span class="code-item" id=5194>LanguageModelDataPart</span> (cont. 3)

<a name="LanguageModelDataPart.LanguageModelDataPart"></a><span class="ts" id=5208 data-target="#details-5208" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">LanguageModelDataPart</span><span>(</span><span class="ident">data</span><span>: </span><span class="type-ref-ts">Uint8Array</span>, <span class="ident">mimeType</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#LanguageModelDataPart">LanguageModelDataPart</a></span>
<div class="details collapse" id="details-5208">
<div class="comment"><p>Construct a generic data part with the given content.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">data</span><span>: </span><span class="type-ref-ts">Uint8Array</span></td><td><div class="comment"><p>The byte data for this part.</p>
</div></td></tr>
<tr><td><span class="ident">mimeType</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The mime type of the data.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#LanguageModelDataPart">LanguageModelDataPart</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="LanguageModelDataPart.data"></a><span class="ts" id=5212 data-target="#details-5212" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">data</span><span>: </span><span class="type-ref-ts">Uint8Array</span></span>
<div class="details collapse" id="details-5212">
<div class="comment"><p>The byte data for this part.</p>
</div>
</div>

## <a name="LanguageModelDataPart"></a><span class="code-item" id=5194>LanguageModelDataPart</span> (cont. 4)

<a name="LanguageModelDataPart.mimeType"></a><span class="ts" id=5211 data-target="#details-5211" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">mimeType</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-5211">
<div class="comment"><p>The mime type which determines how the data property is interpreted.</p>
</div>
</div>
