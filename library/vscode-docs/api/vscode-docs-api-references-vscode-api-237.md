---
title: "VS Code API: <a name=\"DecorationInstanceRenderOptions\"></a><span class=\"code-item\" id=329>DecorationInstanceRenderOption"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"DecorationInstanceRenderOptions\"></a><span class=\"code-item\" id=329>DecorationInstanceRenderOption."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-236.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-238.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DecorationInstanceRenderOptions"></a><span class="code-item" id=329>DecorationInstanceRenderOption.

## <a name="DecorationInstanceRenderOptions"></a><span class="code-item" id=329>DecorationInstanceRenderOptions</span> (cont. 1)

<a name="DecorationInstanceRenderOptions.light"></a><span class="ts" id=330 data-target="#details-330" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">light</span><span>?</span><span>: </span><a class="type-ref" href="#ThemableDecorationInstanceRenderOptions">ThemableDecorationInstanceRenderOptions</a></span>
<div class="details collapse" id="details-330">
<div class="comment"><p>Overwrite options for light themes.</p>
</div>
</div>

## <a name="DecorationOptions"></a><span class="code-item" id=322>DecorationOptions</span>

<div class="comment"><p>Represents options for a specific decoration in a <a href="#TextEditorDecorationType">decoration set</a>.</p>
</div>

#### Properties

<a name="DecorationOptions.hoverMessage"></a><span class="ts" id=324 data-target="#details-324" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">hoverMessage</span><span>?</span><span>: </span><a class="type-ref" href="#MarkdownString">MarkdownString</a> &#124; <a class="type-ref" href="#MarkedString">MarkedString</a> &#124; Array&lt;<span class="type-unknown">MarkdownString | MarkedString</span>&gt;</span>
<div class="details collapse" id="details-324">
<div class="comment"><p>A message that should be rendered when hovering over the decoration.</p>
</div>
</div>

<a name="DecorationOptions.range"></a><span class="ts" id=323 data-target="#details-323" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a></span>
<div class="details collapse" id="details-323">
<div class="comment"><p>Range to which this decoration is applied. The range must not be empty.</p>
</div>
</div>

<a name="DecorationOptions.renderOptions"></a><span class="ts" id=325 data-target="#details-325" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">renderOptions</span><span>?</span><span>: </span><a class="type-ref" href="#DecorationInstanceRenderOptions">DecorationInstanceRenderOptions</a></span>
<div class="details collapse" id="details-325">
<div class="comment"><p>Render options applied to the current decoration. For performance reasons, keep the
number of decoration specific options small, and use decoration types wherever possible.</p>
</div>
</div>
