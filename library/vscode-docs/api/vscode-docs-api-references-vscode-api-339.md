---
title: "VS Code API: <a name=\"IndentationRule\"></a><span class=\"code-item\" id=1646>IndentationRule</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"IndentationRule\"></a><span class=\"code-item\" id=1646>IndentationRule</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-338.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-340.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="IndentationRule"></a><span class="code-item" id=1646>IndentationRule</span> (cont. 1).

## <a name="IndentationRule"></a><span class="code-item" id=1646>IndentationRule</span> (cont. 1)

<a name="IndentationRule.unIndentedLinePattern"></a><span class="ts" id=1650 data-target="#details-1650" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">unIndentedLinePattern</span><span>?</span><span>: </span><span class="type-ref-ts">RegExp</span></span>
<div class="details collapse" id="details-1650">
<div class="comment"><p>If a line matches this pattern, then its indentation should not be changed and it should not be evaluated against the other rules.</p>
</div>
</div>

## <a name="InlayHint"></a><span class="code-item" id=1410>InlayHint</span>

<div class="comment"><p>Inlay hint information.</p>
</div>

#### Constructors

<a name="InlayHint.InlayHint"></a><span class="ts" id=1412 data-target="#details-1412" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">InlayHint</span><span>(</span><span class="ident">position</span><span>: </span><a class="type-ref" href="#Position">Position</a>, <span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#InlayHintLabelPart">InlayHintLabelPart</a>[], <span class="ident">kind</span><span>?</span><span>: </span><a class="type-ref" href="#InlayHintKind">InlayHintKind</a><span>)</span><span>: </span><a class="type-ref" href="#InlayHint">InlayHint</a></span>
<div class="details collapse" id="details-1412">
<div class="comment"><p>Creates a new inlay hint.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">position</span><span>: </span><a class="type-ref" href="#Position">Position</a></td><td><div class="comment"><p>The position of the hint.</p>
</div></td></tr>
<tr><td><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#InlayHintLabelPart">InlayHintLabelPart</a>[]</td><td><div class="comment"><p>The label of the hint.</p>
</div></td></tr>
<tr><td><span class="ident">kind</span><span>?</span><span>: </span><a class="type-ref" href="#InlayHintKind">InlayHintKind</a></td><td><div class="comment"><p>The <a href="#InlayHintKind">kind</a> of the hint.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#InlayHint">InlayHint</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties
