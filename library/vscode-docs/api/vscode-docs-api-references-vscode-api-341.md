---
title: "VS Code API: <a name=\"InlayHint\"></a><span class=\"code-item\" id=1410>InlayHint</span> (cont. 3)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"InlayHint\"></a><span class=\"code-item\" id=1410>InlayHint</span> (cont. 3)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-340.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-342.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="InlayHint"></a><span class="code-item" id=1410>InlayHint</span> (cont. 3).

## <a name="InlayHint"></a><span class="code-item" id=1410>InlayHint</span> (cont. 3)

<a name="InlayHint.tooltip"></a><span class="ts" id=1418 data-target="#details-1418" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">tooltip</span><span>?</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#MarkdownString">MarkdownString</a></span>
<div class="details collapse" id="details-1418">
<div class="comment"><p>The tooltip text when you hover over this item.</p>
<p><em>Note</em> that this property can be set late during
<a href="#InlayHintsProvider.resolveInlayHint">resolving</a> of inlay hints.</p>
</div>
</div>

## <a name="InlayHintKind"></a><span class="code-item" id=1399>InlayHintKind</span>

<div class="comment"><p>Inlay hint kinds.</p>
<p>The kind of an inline hint defines its appearance, e.g the corresponding foreground and background colors are being
used.</p>
</div>

#### Enumeration Members

<a name="InlayHintKind.Type"></a><span class="ts" id=1400 data-target="#details-1400" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Type</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-1400">
<div class="comment"><p>An inlay hint that is for a type annotation.</p>
</div>
</div>

<a name="InlayHintKind.Parameter"></a><span class="ts" id=1401 data-target="#details-1401" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Parameter</span><span>: </span><span class="type-literal">2</span></span>
<div class="details collapse" id="details-1401">
<div class="comment"><p>An inlay hint that is for a parameter.</p>
</div>
</div>

## <a name="InlayHintLabelPart"></a><span class="code-item" id=1402>InlayHintLabelPart</span>

<div class="comment"><p>An inlay hint label part allows for interactive and composite labels of inlay hints.</p>
</div>

#### Constructors

<a name="InlayHintLabelPart.InlayHintLabelPart"></a><span class="ts" id=1404 data-target="#details-1404" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">InlayHintLabelPart</span><span>(</span><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#InlayHintLabelPart">InlayHintLabelPart</a></span>
<div class="details collapse" id="details-1404">
<div class="comment"><p>Creates a new inlay hint label part.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The value of the part.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#InlayHintLabelPart">InlayHintLabelPart</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties
