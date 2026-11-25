---
title: "VS Code API: <a name=\"InlayHintLabelPart\"></a><span class=\"code-item\" id=1402>InlayHintLabelPart</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"InlayHintLabelPart\"></a><span class=\"code-item\" id=1402>InlayHintLabelPart</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-341.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-343.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="InlayHintLabelPart"></a><span class="code-item" id=1402>InlayHintLabelPart</span> (cont. 1).

## <a name="InlayHintLabelPart"></a><span class="code-item" id=1402>InlayHintLabelPart</span> (cont. 1)

<a name="InlayHintLabelPart.command"></a><span class="ts" id=1409 data-target="#details-1409" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">command</span><span>?</span><span>: </span><a class="type-ref" href="#Command">Command</a></span>
<div class="details collapse" id="details-1409">
<div class="comment"><p>An optional command for this label part.</p>
<p>The editor renders parts with commands as clickable links. The command is added to the context menu
when a label part defines <a href="#InlayHintLabelPart.location">location</a> and <a href="#InlayHintLabelPart.command">command</a> .</p>
<p><em>Note</em> that this property can be set late during
<a href="#InlayHintsProvider.resolveInlayHint">resolving</a> of inlay hints.</p>
</div>
</div>

<a name="InlayHintLabelPart.location"></a><span class="ts" id=1408 data-target="#details-1408" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">location</span><span>?</span><span>: </span><a class="type-ref" href="#Location">Location</a></span>
<div class="details collapse" id="details-1408">
<div class="comment"><p>An optional <a href="#Location">source code location</a> that represents this label
part.</p>
<p>The editor will use this location for the hover and for code navigation features: This
part will become a clickable link that resolves to the definition of the symbol at the
given location (not necessarily the location itself), it shows the hover that shows at
the given location, and it shows a context menu with further code navigation commands.</p>
<p><em>Note</em> that this property can be set late during
<a href="#InlayHintsProvider.resolveInlayHint">resolving</a> of inlay hints.</p>
</div>
</div>

## <a name="InlayHintLabelPart"></a><span class="code-item" id=1402>InlayHintLabelPart</span> (cont. 2)

<a name="InlayHintLabelPart.tooltip"></a><span class="ts" id=1407 data-target="#details-1407" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">tooltip</span><span>?</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#MarkdownString">MarkdownString</a></span>
<div class="details collapse" id="details-1407">
<div class="comment"><p>The tooltip text when you hover over this label part.</p>
<p><em>Note</em> that this property can be set late during
<a href="#InlayHintsProvider.resolveInlayHint">resolving</a> of inlay hints.</p>
</div>
</div>

<a name="InlayHintLabelPart.value"></a><span class="ts" id=1406 data-target="#details-1406" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-1406">
<div class="comment"><p>The value of this label part.</p>
</div>
</div>

## <a name="InlayHintsProvider"></a><span class="code-item" id=1423>InlayHintsProvider&lt;T&gt;</span>

<div class="comment"><p>The inlay hints provider interface defines the contract between extensions and
the inlay hints feature.</p>
</div>

#### Events

<a name="InlayHintsProvider.onDidChangeInlayHints"></a><span class="ts" id=1425 data-target="#details-1425" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeInlayHints</span><span>?</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-1425">
<div class="comment"><p>An optional event to signal that inlay hints from this provider have changed.</p>
</div>
</div>

#### Methods
