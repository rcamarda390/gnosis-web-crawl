---
title: "VS Code API: <a name=\"ThemeIcon\"></a><span class=\"code-item\" id=243>ThemeIcon</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"ThemeIcon\"></a><span class=\"code-item\" id=243>ThemeIcon</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-657.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-659.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="ThemeIcon"></a><span class="code-item" id=243>ThemeIcon</span> (cont. 1).

## <a name="ThemeIcon"></a><span class="code-item" id=243>ThemeIcon</span> (cont. 1)

<a name="ThemeIcon.ThemeIcon"></a><span class="ts" id=247 data-target="#details-247" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">ThemeIcon</span><span>(</span><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">color</span><span>?</span><span>: </span><a class="type-ref" href="#ThemeColor">ThemeColor</a><span>)</span><span>: </span><a class="type-ref" href="#ThemeIcon">ThemeIcon</a></span>
<div class="details collapse" id="details-247">
<div class="comment"><p>Creates a reference to a theme icon.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>id of the icon. The available icons are listed in <a href="https://code.visualstudio.com/api/references/icons-in-labels#icon-listing">https://code.visualstudio.com/api/references/icons-in-labels#icon-listing</a>.</p>
</div></td></tr>
<tr><td><span class="ident">color</span><span>?</span><span>: </span><a class="type-ref" href="#ThemeColor">ThemeColor</a></td><td><div class="comment"><p>optional <code>ThemeColor</code> for the icon. The color is currently only used in <a href="#TreeItem">TreeItem</a>.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ThemeIcon">ThemeIcon</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

## <a name="ThemeIcon"></a><span class="code-item" id=243>ThemeIcon</span> (cont. 2)

<a name="ThemeIcon.color"></a><span class="ts" id=251 data-target="#details-251" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">color</span><span>?</span><span>: </span><a class="type-ref" href="#ThemeColor">ThemeColor</a></span>
<div class="details collapse" id="details-251">
<div class="comment"><p>The optional ThemeColor of the icon. The color is currently only used in <a href="#TreeItem">TreeItem</a>.</p>
</div>
</div>

<a name="ThemeIcon.id"></a><span class="ts" id=250 data-target="#details-250" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-250">
<div class="comment"><p>The id of the icon. The available icons are listed in <a href="https://code.visualstudio.com/api/references/icons-in-labels#icon-listing">https://code.visualstudio.com/api/references/icons-in-labels#icon-listing</a>.</p>
</div>
</div>

## <a name="Timeline"></a><span class="code-item" id=3363>Timeline</span>

<div class="comment"><p>A set of timeline items returned by a <a href="#TimelineProvider">TimelineProvider</a> or a <a href="#WorkspaceTimelineProvider">WorkspaceTimelineProvider</a>.</p>
</div>

#### Properties

<a name="Timeline.cursor"></a><span class="ts" id=3365 data-target="#details-3365" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">cursor</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-3365">
<div class="comment"><p>A provider-defined cursor for requesting the items that come after the ones returned, see
<a href="#TimelineOptions.cursor">TimelineOptions.cursor</a>. Omit when there are no more items.</p>
</div>
</div>

<a name="Timeline.items"></a><span class="ts" id=3364 data-target="#details-3364" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">items</span><span>: </span>readonly <a class="type-ref" href="#TimelineItem">TimelineItem</a>[]</span>
<div class="details collapse" id="details-3364">
<div class="comment"><p>The timeline items, ordered from newest to oldest.</p>
</div>
</div>
