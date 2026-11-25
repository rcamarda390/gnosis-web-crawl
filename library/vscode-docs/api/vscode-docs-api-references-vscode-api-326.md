---
title: "VS Code API: <a name=\"FileWillRenameEvent\"></a><span class=\"code-item\" id=3322>FileWillRenameEvent</span> (cont. 3)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"FileWillRenameEvent\"></a><span class=\"code-item\" id=3322>FileWillRenameEvent</span> (cont. 3)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-325.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-327.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="FileWillRenameEvent"></a><span class="code-item" id=3322>FileWillRenameEvent</span> (cont. 3).

## <a name="FileWillRenameEvent"></a><span class="code-item" id=3322>FileWillRenameEvent</span> (cont. 3)

<a name="FileWillRenameEvent.waitUntil"></a><span class="ts" id=3331 data-target="#details-3331" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">waitUntil</span><span>(</span><span class="ident">thenable</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">any</span>&gt;<span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-3331">
<div class="comment"><p>Allows to pause the event until the provided thenable resolves.</p>
<p><em>Note:</em> This function can only be called during event dispatch.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">thenable</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">any</span>&gt;</td><td><div class="comment"><p>A thenable that delays saving.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="FoldingContext"></a><span class="code-item" id=1448>FoldingContext</span>

<div class="comment"><p>Folding context (for future use)</p>
</div>

## <a name="FoldingRange"></a><span class="code-item" id=1435>FoldingRange</span>

<div class="comment"><p>A line based folding range. To be valid, start and end line must be bigger than zero and smaller than the number of lines in the document.
Invalid ranges will be ignored.</p>
</div>

#### Constructors

<a name="FoldingRange.FoldingRange"></a><span class="ts" id=1437 data-target="#details-1437" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">FoldingRange</span><span>(</span><span class="ident">start</span><span>: </span><span class="type-intrinsic">number</span>, <span class="ident">end</span><span>: </span><span class="type-intrinsic">number</span>, <span class="ident">kind</span><span>?</span><span>: </span><a class="type-ref" href="#FoldingRangeKind">FoldingRangeKind</a><span>)</span><span>: </span><a class="type-ref" href="#FoldingRange">FoldingRange</a></span>
<div class="details collapse" id="details-1437">
<div class="comment"><p>Creates a new folding range.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">start</span><span>: </span><span class="type-intrinsic">number</span></td><td><div class="comment"><p>The start line of the folded range.</p>
</div></td></tr>
<tr><td><span class="ident">end</span><span>: </span><span class="type-intrinsic">number</span></td><td><div class="comment"><p>The end line of the folded range.</p>
</div></td></tr>
<tr><td><span class="ident">kind</span><span>?</span><span>: </span><a class="type-ref" href="#FoldingRangeKind">FoldingRangeKind</a></td><td><div class="comment"><p>The kind of the folding range.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#FoldingRange">FoldingRange</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties
