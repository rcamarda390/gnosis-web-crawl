---
title: "VS Code API: <a name=\"Hover\"></a><span class=\"code-item\" id=726>Hover</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"Hover\"></a><span class=\"code-item\" id=726>Hover</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-334.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-336.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="Hover"></a><span class="code-item" id=726>Hover</span>.

## <a name="Hover"></a><span class="code-item" id=726>Hover</span>

<div class="comment"><p>A hover represents additional information for a symbol or word. Hovers are
rendered in a tooltip-like widget.</p>
</div>

#### Constructors

<a name="Hover.Hover"></a><span class="ts" id=728 data-target="#details-728" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Hover</span><span>(</span><span class="ident">contents</span><span>: </span><a class="type-ref" href="#MarkdownString">MarkdownString</a> &#124; <a class="type-ref" href="#MarkedString">MarkedString</a> &#124; Array&lt;<span class="type-unknown">MarkdownString | MarkedString</span>&gt;, <span class="ident">range</span><span>?</span><span>: </span><a class="type-ref" href="#Range">Range</a><span>)</span><span>: </span><a class="type-ref" href="#Hover">Hover</a></span>
<div class="details collapse" id="details-728">
<div class="comment"><p>Creates a new hover object.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">contents</span><span>: </span><a class="type-ref" href="#MarkdownString">MarkdownString</a> &#124; <a class="type-ref" href="#MarkedString">MarkedString</a> &#124; Array&lt;<span class="type-unknown">MarkdownString | MarkedString</span>&gt;</td><td><div class="comment"><p>The contents of the hover.</p>
</div></td></tr>
<tr><td><span class="ident">range</span><span>?</span><span>: </span><a class="type-ref" href="#Range">Range</a></td><td><div class="comment"><p>The range to which the hover applies.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Hover">Hover</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

## <a name="Hover"></a><span class="code-item" id=726>Hover</span> (cont. 1)

<a name="Hover.contents"></a><span class="ts" id=731 data-target="#details-731" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">contents</span><span>: </span>Array&lt;<a class="type-ref" href="#MarkdownString">MarkdownString</a> &#124; <a class="type-ref" href="#MarkedString">MarkedString</a>&gt;</span>
<div class="details collapse" id="details-731">
<div class="comment"><p>The contents of this hover.</p>
</div>
</div>

<a name="Hover.range"></a><span class="ts" id=732 data-target="#details-732" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">range</span><span>?</span><span>: </span><a class="type-ref" href="#Range">Range</a></span>
<div class="details collapse" id="details-732">
<div class="comment"><p>The range to which this hover applies. When missing, the
editor will use the range at the current position or the
current position itself.</p>
</div>
</div>

## <a name="HoverProvider"></a><span class="code-item" id=733>HoverProvider</span>

<div class="comment"><p>The hover provider interface defines the contract between extensions and
the <a href="https://code.visualstudio.com/docs/editor/intellisense">hover</a>-feature.</p>
</div>

#### Methods
