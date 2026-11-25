---
title: "VS Code API: <a name=\"TextEditorOptionsChangeEvent\"></a><span class=\"code-item\" id=179>TextEditorOptionsChangeEvent</spa"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TextEditorOptionsChangeEvent\"></a><span class=\"code-item\" id=179>TextEditorOptionsChangeEvent</spa."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-646.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-648.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TextEditorOptionsChangeEvent"></a><span class="code-item" id=179>TextEditorOptionsChangeEvent</spa.

## <a name="TextEditorOptionsChangeEvent"></a><span class="code-item" id=179>TextEditorOptionsChangeEvent</span>

<div class="comment"><p>Represents an event describing the change in a <a href="#TextEditor.options">text editor&#39;s options</a>.</p>
</div>

#### Properties

<a name="TextEditorOptionsChangeEvent.options"></a><span class="ts" id=181 data-target="#details-181" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">options</span><span>: </span><a class="type-ref" href="#TextEditorOptions">TextEditorOptions</a></span>
<div class="details collapse" id="details-181">
<div class="comment"><p>The new value for the <a href="#TextEditor.options">text editor&#39;s options</a>.</p>
</div>
</div>

<a name="TextEditorOptionsChangeEvent.textEditor"></a><span class="ts" id=180 data-target="#details-180" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">textEditor</span><span>: </span><a class="type-ref" href="#TextEditor">TextEditor</a></span>
<div class="details collapse" id="details-180">
<div class="comment"><p>The <a href="#TextEditor">text editor</a> for which the options have changed.</p>
</div>
</div>

## <a name="TextEditorRevealType"></a><span class="code-item" id=207>TextEditorRevealType</span>

<div class="comment"><p>Represents different <a href="#TextEditor.revealRange">reveal</a> strategies in a text editor.</p>
</div>

#### Enumeration Members

<a name="TextEditorRevealType.Default"></a><span class="ts" id=208 data-target="#details-208" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Default</span><span>: </span><span class="type-literal">0</span></span>
<div class="details collapse" id="details-208">
<div class="comment"><p>The range will be revealed with as little scrolling as possible.</p>
</div>
</div>

<a name="TextEditorRevealType.InCenter"></a><span class="ts" id=209 data-target="#details-209" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">InCenter</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-209">
<div class="comment"><p>The range will always be revealed in the center of the viewport.</p>
</div>
</div>

<a name="TextEditorRevealType.InCenterIfOutsideViewport"></a><span class="ts" id=210 data-target="#details-210" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">InCenterIfOutsideViewport</span><span>: </span><span class="type-literal">2</span></span>
<div class="details collapse" id="details-210">
<div class="comment"><p>If the range is outside the viewport, it will be revealed in the center of the viewport.
Otherwise, it will be revealed with as little scrolling as possible.</p>
</div>
</div>

<a name="TextEditorRevealType.AtTop"></a><span class="ts" id=211 data-target="#details-211" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">AtTop</span><span>: </span><span class="type-literal">3</span></span>
<div class="details collapse" id="details-211">
<div class="comment"><p>The range will always be revealed at the top of the viewport.</p>
</div>
</div>
