---
title: "VS Code API: <a name=\"ParameterInformation\"></a><span class=\"code-item\" id=1186>ParameterInformation</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"ParameterInformation\"></a><span class=\"code-item\" id=1186>ParameterInformation</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-454.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-456.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="ParameterInformation"></a><span class="code-item" id=1186>ParameterInformation</span>.

## <a name="ParameterInformation"></a><span class="code-item" id=1186>ParameterInformation</span>

<div class="comment"><p>Represents a parameter of a callable-signature. A parameter can
have a label and a doc-comment.</p>
</div>

#### Constructors

<a name="ParameterInformation.ParameterInformation"></a><span class="ts" id=1188 data-target="#details-1188" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">ParameterInformation</span><span>(</span><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span> &#124; [<span class="type-intrinsic">number</span>, <span class="type-intrinsic">number</span>], <span class="ident">documentation</span><span>?</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#MarkdownString">MarkdownString</a><span>)</span><span>: </span><a class="type-ref" href="#ParameterInformation">ParameterInformation</a></span>
<div class="details collapse" id="details-1188">
<div class="comment"><p>Creates a new parameter information object.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span> &#124; [<span class="type-intrinsic">number</span>, <span class="type-intrinsic">number</span>]</td><td><div class="comment"><p>A label string or inclusive start and exclusive end offsets within its containing signature label.</p>
</div></td></tr>
<tr><td><span class="ident">documentation</span><span>?</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#MarkdownString">MarkdownString</a></td><td><div class="comment"><p>A doc string.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ParameterInformation">ParameterInformation</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

## <a name="ParameterInformation"></a><span class="code-item" id=1186>ParameterInformation</span> (cont. 1)

<a name="ParameterInformation.documentation"></a><span class="ts" id=1192 data-target="#details-1192" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">documentation</span><span>?</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#MarkdownString">MarkdownString</a></span>
<div class="details collapse" id="details-1192">
<div class="comment"><p>The human-readable doc-comment of this signature. Will be shown
in the UI but can be omitted.</p>
</div>
</div>

<a name="ParameterInformation.label"></a><span class="ts" id=1191 data-target="#details-1191" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span> &#124; [<span class="type-intrinsic">number</span>, <span class="type-intrinsic">number</span>]</span>
<div class="details collapse" id="details-1191">
<div class="comment"><p>The label of this signature.</p>
<p>Either a string or inclusive start and exclusive end offsets within its containing
<a href="#SignatureInformation.label">signature label</a>. <em>Note</em>: A label of type string must be
a substring of its containing signature information&#39;s <a href="#SignatureInformation.label">label</a>.</p>
</div>
</div>
