---
title: "VS Code API: <a name=\"InlineValueText\"></a><span class=\"code-item\" id=752>InlineValueText</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"InlineValueText\"></a><span class=\"code-item\" id=752>InlineValueText</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-350.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-352.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="InlineValueText"></a><span class="code-item" id=752>InlineValueText</span>.

## <a name="InlineValueText"></a><span class="code-item" id=752>InlineValueText</span>

<div class="comment"><p>Provide inline value as text.</p>
</div>

#### Constructors

<a name="InlineValueText.InlineValueText"></a><span class="ts" id=754 data-target="#details-754" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">InlineValueText</span><span>(</span><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a>, <span class="ident">text</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#InlineValueText">InlineValueText</a></span>
<div class="details collapse" id="details-754">
<div class="comment"><p>Creates a new InlineValueText object.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a></td><td><div class="comment"><p>The document line where to show the inline value.</p>
</div></td></tr>
<tr><td><span class="ident">text</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The value to be shown for the line.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#InlineValueText">InlineValueText</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="InlineValueText.range"></a><span class="ts" id=757 data-target="#details-757" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a></span>
<div class="details collapse" id="details-757">
<div class="comment"><p>The document range for which the inline value applies.</p>
</div>
</div>

## <a name="InlineValueText"></a><span class="code-item" id=752>InlineValueText</span> (cont. 1)

<a name="InlineValueText.text"></a><span class="ts" id=758 data-target="#details-758" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">text</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-758">
<div class="comment"><p>The text of the inline value.</p>
</div>
</div>

## <a name="InlineValueVariableLookup"></a><span class="code-item" id=759>InlineValueVariableLookup</span>

<div class="comment"><p>Provide inline value through a variable lookup.
If only a range is specified, the variable name will be extracted from the underlying document.
An optional variable name can be used to override the extracted name.</p>
</div>

#### Constructors
