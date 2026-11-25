---
title: "VS Code API: <a name=\"LanguageModelDataPart\"></a><span class=\"code-item\" id=5194>LanguageModelDataPart</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"LanguageModelDataPart\"></a><span class=\"code-item\" id=5194>LanguageModelDataPart</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-375.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-377.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="LanguageModelDataPart"></a><span class="code-item" id=5194>LanguageModelDataPart</span>.

## <a name="LanguageModelDataPart"></a><span class="code-item" id=5194>LanguageModelDataPart</span>

<div class="comment"><p>A language model response part containing arbitrary data. Can be used in <a href="#LanguageModelChatResponse">responses</a>,
<a href="#LanguageModelChatMessage">chat messages</a>, <a href="#LanguageModelToolResult">tool results</a>, and other language model interactions.</p>
</div>

#### Static

<a name="LanguageModelDataPart.image"></a><span class="ts" id=5196 data-target="#details-5196" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">image</span><span>(</span><span class="ident">data</span><span>: </span><span class="type-ref-ts">Uint8Array</span>, <span class="ident">mime</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#LanguageModelDataPart">LanguageModelDataPart</a></span>
<div class="details collapse" id="details-5196">
<div class="comment"><p>Create a new <a href="#LanguageModelDataPart">LanguageModelDataPart</a> for an image.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">data</span><span>: </span><span class="type-ref-ts">Uint8Array</span></td><td><div class="comment"><p>Binary image data</p>
</div></td></tr>
<tr><td><span class="ident">mime</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The MIME type of the image. Common values are <code>image/png</code> and <code>image/jpeg</code>.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#LanguageModelDataPart">LanguageModelDataPart</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="LanguageModelDataPart"></a><span class="code-item" id=5194>LanguageModelDataPart</span> (cont. 1)

<a name="LanguageModelDataPart.json"></a><span class="ts" id=5200 data-target="#details-5200" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">json</span><span>(</span><span class="ident">value</span><span>: </span><span class="type-intrinsic">any</span>, <span class="ident">mime</span><span>?</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#LanguageModelDataPart">LanguageModelDataPart</a></span>
<div class="details collapse" id="details-5200">
<div class="comment"><p>Create a new <a href="#LanguageModelDataPart">LanguageModelDataPart</a> for a json.</p>
<p><em>Note</em> that this function is not expecting &quot;stringified JSON&quot; but
an object that can be stringified. This function will throw an error
when the passed value cannot be JSON-stringified.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">value</span><span>: </span><span class="type-intrinsic">any</span></td><td><div class="comment"><p>A JSON-stringifyable value.</p>
</div></td></tr>
<tr><td><span class="ident">mime</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>Optional MIME type, defaults to <code>application/json</code></p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#LanguageModelDataPart">LanguageModelDataPart</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
