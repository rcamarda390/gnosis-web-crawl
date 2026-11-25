---
title: "VS Code API: <a name=\"LinkedEditingRanges\"></a><span class=\"code-item\" id=1543>LinkedEditingRanges</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"LinkedEditingRanges\"></a><span class=\"code-item\" id=1543>LinkedEditingRanges</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-390.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-392.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="LinkedEditingRanges"></a><span class="code-item" id=1543>LinkedEditingRanges</span>.

## <a name="LinkedEditingRanges"></a><span class="code-item" id=1543>LinkedEditingRanges</span>

<div class="comment"><p>Represents a list of ranges that can be edited together along with a word pattern to describe valid range contents.</p>
</div>

#### Constructors

<a name="LinkedEditingRanges.LinkedEditingRanges"></a><span class="ts" id=1545 data-target="#details-1545" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">LinkedEditingRanges</span><span>(</span><span class="ident">ranges</span><span>: </span><a class="type-ref" href="#Range">Range</a>[], <span class="ident">wordPattern</span><span>?</span><span>: </span><span class="type-ref-ts">RegExp</span><span>)</span><span>: </span><a class="type-ref" href="#LinkedEditingRanges">LinkedEditingRanges</a></span>
<div class="details collapse" id="details-1545">
<div class="comment"><p>Create a new linked editing ranges object.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">ranges</span><span>: </span><a class="type-ref" href="#Range">Range</a>[]</td><td><div class="comment"><p>A list of ranges that can be edited together</p>
</div></td></tr>
<tr><td><span class="ident">wordPattern</span><span>?</span><span>: </span><span class="type-ref-ts">RegExp</span></td><td><div class="comment"><p>An optional word pattern that describes valid contents for the given ranges</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#LinkedEditingRanges">LinkedEditingRanges</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

## <a name="LinkedEditingRanges"></a><span class="code-item" id=1543>LinkedEditingRanges</span> (cont. 1)

<a name="LinkedEditingRanges.ranges"></a><span class="ts" id=1548 data-target="#details-1548" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">ranges</span><span>: </span><a class="type-ref" href="#Range">Range</a>[]</span>
<div class="details collapse" id="details-1548">
<div class="comment"><p>A list of ranges that can be edited together. The ranges must have
identical length and text content. The ranges cannot overlap.</p>
</div>
</div>

<a name="LinkedEditingRanges.wordPattern"></a><span class="ts" id=1549 data-target="#details-1549" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">wordPattern</span><span>: </span><span class="type-ref-ts">RegExp</span></span>
<div class="details collapse" id="details-1549">
<div class="comment"><p>An optional word pattern that describes valid contents for the given ranges.
If no pattern is provided, the language configuration&#39;s word pattern will be used.</p>
</div>
</div>
