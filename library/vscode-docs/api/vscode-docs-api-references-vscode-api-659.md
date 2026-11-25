---
title: "VS Code API: <a name=\"TimelineItem\"></a><span class=\"code-item\" id=3345>TimelineItem</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TimelineItem\"></a><span class=\"code-item\" id=3345>TimelineItem</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-658.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-660.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TimelineItem"></a><span class="code-item" id=3345>TimelineItem</span>.

## <a name="TimelineItem"></a><span class="code-item" id=3345>TimelineItem</span>

<div class="comment"><p>An entry in a timeline, such as a commit or a saved version of a file.</p>
</div>

#### Constructors

<a name="TimelineItem.TimelineItem"></a><span class="ts" id=3347 data-target="#details-3347" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">TimelineItem</span><span>(</span><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">timestamp</span><span>: </span><span class="type-intrinsic">number</span><span>)</span><span>: </span><a class="type-ref" href="#TimelineItem">TimelineItem</a></span>
<div class="details collapse" id="details-3347">
<div class="comment"></div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>A human-readable string describing the timeline item.</p>
</div></td></tr>
<tr><td><span class="ident">timestamp</span><span>: </span><span class="type-intrinsic">number</span></td><td><div class="comment"><p>When the item occurred, in milliseconds since 1 January 1970 00:00:00 UTC.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#TimelineItem">TimelineItem</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="TimelineItem"></a><span class="code-item" id=3345>TimelineItem</span> (cont. 1)

<a name="TimelineItem.TimelineItem"></a><span class="ts" id=3350 data-target="#details-3350" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">TimelineItem</span><span>(</span><span class="ident">resourceUri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a>, <span class="ident">timestamp</span><span>: </span><span class="type-intrinsic">number</span><span>)</span><span>: </span><a class="type-ref" href="#TimelineItem">TimelineItem</a></span>
<div class="details collapse" id="details-3350">
<div class="comment"></div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">resourceUri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>The <a href="#Uri">Uri</a> of the resource&#39;s content as of this item, see <a href="#TimelineItem.resourceUri">TimelineItem.resourceUri</a>.</p>
</div></td></tr>
<tr><td><span class="ident">timestamp</span><span>: </span><span class="type-intrinsic">number</span></td><td><div class="comment"><p>When the item occurred, in milliseconds since 1 January 1970 00:00:00 UTC.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#TimelineItem">TimelineItem</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="TimelineItem.accessibilityInformation"></a><span class="ts" id=3362 data-target="#details-3362" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">accessibilityInformation</span><span>?</span><span>: </span><a class="type-ref" href="#AccessibilityInformation">AccessibilityInformation</a></span>
<div class="details collapse" id="details-3362">
<div class="comment"><p>Accessibility information used when screen reader interacts with this timeline item.</p>
</div>
</div>
