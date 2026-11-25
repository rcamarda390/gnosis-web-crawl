---
title: "VS Code API: <a name=\"SelectionRange\"></a><span class=\"code-item\" id=1456>SelectionRange</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"SelectionRange\"></a><span class=\"code-item\" id=1456>SelectionRange</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-506.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-508.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="SelectionRange"></a><span class="code-item" id=1456>SelectionRange</span>.

## <a name="SelectionRange"></a><span class="code-item" id=1456>SelectionRange</span>

<div class="comment"><p>A selection range represents a part of a selection hierarchy. A selection range
may have a parent selection range that contains it.</p>
</div>

#### Constructors

<a name="SelectionRange.SelectionRange"></a><span class="ts" id=1458 data-target="#details-1458" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">SelectionRange</span><span>(</span><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a>, <span class="ident">parent</span><span>?</span><span>: </span><a class="type-ref" href="#SelectionRange">SelectionRange</a><span>)</span><span>: </span><a class="type-ref" href="#SelectionRange">SelectionRange</a></span>
<div class="details collapse" id="details-1458">
<div class="comment"><p>Creates a new selection range.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a></td><td><div class="comment"><p>The range of the selection range.</p>
</div></td></tr>
<tr><td><span class="ident">parent</span><span>?</span><span>: </span><a class="type-ref" href="#SelectionRange">SelectionRange</a></td><td><div class="comment"><p>The parent of the selection range.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#SelectionRange">SelectionRange</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

## <a name="SelectionRange"></a><span class="code-item" id=1456>SelectionRange</span> (cont. 1)

<a name="SelectionRange.parent"></a><span class="ts" id=1462 data-target="#details-1462" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">parent</span><span>?</span><span>: </span><a class="type-ref" href="#SelectionRange">SelectionRange</a></span>
<div class="details collapse" id="details-1462">
<div class="comment"><p>The parent selection range containing this range.</p>
</div>
</div>

<a name="SelectionRange.range"></a><span class="ts" id=1461 data-target="#details-1461" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a></span>
<div class="details collapse" id="details-1461">
<div class="comment"><p>The <a href="#Range">Range</a> of this selection range.</p>
</div>
</div>

## <a name="SelectionRangeProvider"></a><span class="code-item" id=1463>SelectionRangeProvider</span>

<div class="comment"><p>The selection range provider interface defines the contract between extensions and the &quot;Expand and Shrink Selection&quot; feature.</p>
</div>

#### Methods
