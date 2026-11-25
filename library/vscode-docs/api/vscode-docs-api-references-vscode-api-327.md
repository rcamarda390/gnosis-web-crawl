---
title: "VS Code API: <a name=\"FoldingRange\"></a><span class=\"code-item\" id=1435>FoldingRange</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"FoldingRange\"></a><span class=\"code-item\" id=1435>FoldingRange</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-326.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-328.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="FoldingRange"></a><span class="code-item" id=1435>FoldingRange</span> (cont. 1).

## <a name="FoldingRange"></a><span class="code-item" id=1435>FoldingRange</span> (cont. 1)

<a name="FoldingRange.end"></a><span class="ts" id=1442 data-target="#details-1442" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">end</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-1442">
<div class="comment"><p>The zero-based end line of the range to fold. The folded area ends with the line&#39;s last character.
To be valid, the end must be zero or larger and smaller than the number of lines in the document.</p>
</div>
</div>

<a name="FoldingRange.kind"></a><span class="ts" id=1443 data-target="#details-1443" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">kind</span><span>?</span><span>: </span><a class="type-ref" href="#FoldingRangeKind">FoldingRangeKind</a></span>
<div class="details collapse" id="details-1443">
<div class="comment"><p>Describes the <a href="#FoldingRangeKind">Kind</a> of the folding range such as <a href="#FoldingRangeKind.Comment">Comment</a> or
<a href="#FoldingRangeKind.Region">Region</a>. The kind is used to categorize folding ranges and used by commands
like &#39;Fold all comments&#39;. See
<a href="#FoldingRangeKind">FoldingRangeKind</a> for an enumeration of all kinds.
If not set, the range is originated from a syntax element.</p>
</div>
</div>

<a name="FoldingRange.start"></a><span class="ts" id=1441 data-target="#details-1441" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">start</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-1441">
<div class="comment"><p>The zero-based start line of the range to fold. The folded area starts after the line&#39;s last character.
To be valid, the end must be zero or larger and smaller than the number of lines in the document.</p>
</div>
</div>

## <a name="FoldingRangeKind"></a><span class="code-item" id=1444>FoldingRangeKind</span>

<div class="comment"><p>An enumeration of specific folding range kinds. The kind is an optional field of a <a href="#FoldingRange">FoldingRange</a>
and is used to distinguish specific folding ranges such as ranges originated from comments. The kind is used by commands like
<code>Fold all comments</code> or <code>Fold all regions</code>.
If the kind is not set on the range, the range originated from a syntax element other than comments, imports or region markers.</p>
</div>

#### Enumeration Members

<a name="FoldingRangeKind.Comment"></a><span class="ts" id=1445 data-target="#details-1445" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Comment</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-1445">
<div class="comment"><p>Kind for folding range representing a comment.</p>
</div>
</div>

<a name="FoldingRangeKind.Imports"></a><span class="ts" id=1446 data-target="#details-1446" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Imports</span><span>: </span><span class="type-literal">2</span></span>
<div class="details collapse" id="details-1446">
<div class="comment"><p>Kind for folding range representing a import.</p>
</div>
</div>

<a name="FoldingRangeKind.Region"></a><span class="ts" id=1447 data-target="#details-1447" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Region</span><span>: </span><span class="type-literal">3</span></span>
<div class="details collapse" id="details-1447">
<div class="comment"><p>Kind for folding range representing regions originating from folding markers like <code>#region</code> and <code>#endregion</code>.</p>
</div>
</div>
