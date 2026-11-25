---
title: "VS Code API: <a name=\"InlayHint\"></a><span class=\"code-item\" id=1410>InlayHint</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"InlayHint\"></a><span class=\"code-item\" id=1410>InlayHint</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-339.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-341.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="InlayHint"></a><span class="code-item" id=1410>InlayHint</span> (cont. 1).

## <a name="InlayHint"></a><span class="code-item" id=1410>InlayHint</span> (cont. 1)

<a name="InlayHint.kind"></a><span class="ts" id=1419 data-target="#details-1419" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">kind</span><span>?</span><span>: </span><a class="type-ref" href="#InlayHintKind">InlayHintKind</a></span>
<div class="details collapse" id="details-1419">
<div class="comment"><p>The kind of this hint. The inlay hint kind defines the appearance of this inlay hint.</p>
</div>
</div>

<a name="InlayHint.label"></a><span class="ts" id=1417 data-target="#details-1417" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#InlayHintLabelPart">InlayHintLabelPart</a>[]</span>
<div class="details collapse" id="details-1417">
<div class="comment"><p>The label of this hint. A human readable string or an array of <a href="#InlayHintLabelPart">label parts</a>.</p>
<p><em>Note</em> that neither the string nor the label part can be empty.</p>
</div>
</div>

<a name="InlayHint.paddingLeft"></a><span class="ts" id=1421 data-target="#details-1421" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">paddingLeft</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-1421">
<div class="comment"><p>Render padding before the hint. Padding will use the editor&#39;s background color,
not the background color of the hint itself. That means padding can be used to visually
align/separate an inlay hint.</p>
</div>
</div>

## <a name="InlayHint"></a><span class="code-item" id=1410>InlayHint</span> (cont. 2)

<a name="InlayHint.paddingRight"></a><span class="ts" id=1422 data-target="#details-1422" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">paddingRight</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-1422">
<div class="comment"><p>Render padding after the hint. Padding will use the editor&#39;s background color,
not the background color of the hint itself. That means padding can be used to visually
align/separate an inlay hint.</p>
</div>
</div>

<a name="InlayHint.position"></a><span class="ts" id=1416 data-target="#details-1416" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">position</span><span>: </span><a class="type-ref" href="#Position">Position</a></span>
<div class="details collapse" id="details-1416">
<div class="comment"><p>The position of this hint.</p>
<p>If multiple hints have the same position, they will be shown in the order
they appear in the results.</p>
</div>
</div>

<a name="InlayHint.textEdits"></a><span class="ts" id=1420 data-target="#details-1420" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">textEdits</span><span>?</span><span>: </span><a class="type-ref" href="#TextEdit">TextEdit</a>[]</span>
<div class="details collapse" id="details-1420">
<div class="comment"><p>Optional <a href="#TextEdit">text edits</a> that are performed when accepting this inlay hint. The default
gesture for accepting an inlay hint is the double click.</p>
<p><em>Note</em> that edits are expected to change the document so that the inlay hint (or its nearest variant) is
now part of the document and the inlay hint itself is now obsolete.</p>
<p><em>Note</em> that this property can be set late during
<a href="#InlayHintsProvider.resolveInlayHint">resolving</a> of inlay hints.</p>
</div>
</div>
