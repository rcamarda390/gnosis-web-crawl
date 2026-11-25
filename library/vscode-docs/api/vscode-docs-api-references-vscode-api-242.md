---
title: "VS Code API: <a name=\"DecorationRenderOptions\"></a><span class=\"code-item\" id=293>DecorationRenderOptions</span> (cont. "
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"DecorationRenderOptions\"></a><span class=\"code-item\" id=293>DecorationRenderOptions</span> (cont. ."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-241.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-243.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DecorationRenderOptions"></a><span class="code-item" id=293>DecorationRenderOptions</span> (cont. .

## <a name="DecorationRenderOptions"></a><span class="code-item" id=293>DecorationRenderOptions</span> (cont. 7)

<a name="DecorationRenderOptions.outlineWidth"></a><span class="ts" id=303 data-target="#details-303" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">outlineWidth</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-303">
<div class="comment"><p>CSS styling property that will be applied to text enclosed by a decoration.
Better use &#39;outline&#39; for setting one or more of the individual outline properties.</p>
</div>
</div>

<a name="DecorationRenderOptions.overviewRulerColor"></a><span class="ts" id=319 data-target="#details-319" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">overviewRulerColor</span><span>?</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#ThemeColor">ThemeColor</a></span>
<div class="details collapse" id="details-319">
<div class="comment"><p>The color of the decoration in the overview ruler. Use rgba() and define transparent colors to play well with other decorations.</p>
</div>
</div>

<a name="DecorationRenderOptions.overviewRulerLane"></a><span class="ts" id=296 data-target="#details-296" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">overviewRulerLane</span><span>?</span><span>: </span><a class="type-ref" href="#OverviewRulerLane">OverviewRulerLane</a></span>
<div class="details collapse" id="details-296">
<div class="comment"><p>The position in the overview ruler where the decoration should be rendered.</p>
</div>
</div>

## <a name="DecorationRenderOptions"></a><span class="code-item" id=293>DecorationRenderOptions</span> (cont. 8)

<a name="DecorationRenderOptions.rangeBehavior"></a><span class="ts" id=295 data-target="#details-295" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">rangeBehavior</span><span>?</span><span>: </span><a class="type-ref" href="#DecorationRangeBehavior">DecorationRangeBehavior</a></span>
<div class="details collapse" id="details-295">
<div class="comment"><p>Customize the growing behavior of the decoration when edits occur at the edges of the decoration&#39;s range.
Defaults to <code>DecorationRangeBehavior.OpenOpen</code>.</p>
</div>
</div>

<a name="DecorationRenderOptions.textDecoration"></a><span class="ts" id=312 data-target="#details-312" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">textDecoration</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-312">
<div class="comment"><p>CSS styling property that will be applied to text enclosed by a decoration.</p>
</div>
</div>

## <a name="Definition"></a><span class="code-item" id=674>Definition</span>

<div class="comment"><p>The definition of a symbol represented as one or many <a href="#Location">locations</a>.
For most programming languages there is only one location at which a symbol is
defined.</p>
</div>

<a name="Definition"></a><span class="ts" id=674 data-target="#details-674" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Definition</span><span>: </span><a class="type-ref" href="#Location">Location</a> &#124; <a class="type-ref" href="#Location">Location</a>[]</span>

## <a name="DefinitionLink"></a><span class="code-item" id=673>DefinitionLink</span>

<div class="comment"><p>Information about where a symbol is defined.</p>
<p>Provides additional metadata over normal <a href="#Location">Location</a> definitions, including the range of
the defining symbol</p>
</div>

<a name="DefinitionLink"></a><span class="ts" id=673 data-target="#details-673" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">DefinitionLink</span><span>: </span><a class="type-ref" href="#LocationLink">LocationLink</a></span>
