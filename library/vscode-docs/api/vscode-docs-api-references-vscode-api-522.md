---
title: "VS Code API: <a name=\"SignatureInformation\"></a><span class=\"code-item\" id=1193>SignatureInformation</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"SignatureInformation\"></a><span class=\"code-item\" id=1193>SignatureInformation</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-521.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-523.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="SignatureInformation"></a><span class="code-item" id=1193>SignatureInformation</span> (cont. 1).

## <a name="SignatureInformation"></a><span class="code-item" id=1193>SignatureInformation</span> (cont. 1)

<a name="SignatureInformation.activeParameter"></a><span class="ts" id=1201 data-target="#details-1201" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">activeParameter</span><span>?</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-1201">
<div class="comment"><p>The index of the active parameter.</p>
<p>If provided, this is used in place of <a href="#SignatureHelp.activeParameter">SignatureHelp.activeParameter</a>.</p>
</div>
</div>

<a name="SignatureInformation.documentation"></a><span class="ts" id=1199 data-target="#details-1199" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">documentation</span><span>?</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#MarkdownString">MarkdownString</a></span>
<div class="details collapse" id="details-1199">
<div class="comment"><p>The human-readable doc-comment of this signature. Will be shown
in the UI but can be omitted.</p>
</div>
</div>

<a name="SignatureInformation.label"></a><span class="ts" id=1198 data-target="#details-1198" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-1198">
<div class="comment"><p>The label of this signature. Will be shown in
the UI.</p>
</div>
</div>

<a name="SignatureInformation.parameters"></a><span class="ts" id=1200 data-target="#details-1200" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">parameters</span><span>: </span><a class="type-ref" href="#ParameterInformation">ParameterInformation</a>[]</span>
<div class="details collapse" id="details-1200">
<div class="comment"><p>The parameters of this signature.</p>
</div>
</div>

## <a name="SnippetString"></a><span class="code-item" id=1044>SnippetString</span>

<div class="comment"><p>A snippet string is a template which allows to insert text
and to control the editor cursor when insertion happens.</p>
<p>A snippet can define tab stops and placeholders with <code>$1</code>, <code>$2</code>
and <code>${3:foo}</code>. <code>$0</code> defines the final tab stop, it defaults to
the end of the snippet. Variables are defined with <code>$name</code> and
<code>${name:default value}</code>. Also see
<a href="https://code.visualstudio.com/docs/editor/userdefinedsnippets#_create-your-own-snippets">the full snippet syntax</a>.</p>
</div>

#### Constructors

<a name="SnippetString.SnippetString"></a><span class="ts" id=1046 data-target="#details-1046" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">SnippetString</span><span>(</span><span class="ident">value</span><span>?</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#SnippetString">SnippetString</a></span>
<div class="details collapse" id="details-1046">
<div class="comment"><p>Create a new snippet string.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">value</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>A snippet string.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#SnippetString">SnippetString</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties
