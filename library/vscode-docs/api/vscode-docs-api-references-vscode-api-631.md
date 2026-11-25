---
title: "VS Code API: <a name=\"TextDocumentContentChangeEvent\"></a><span class=\"code-item\" id=3278>TextDocumentContentChangeEvent"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TextDocumentContentChangeEvent\"></a><span class=\"code-item\" id=3278>TextDocumentContentChangeEvent."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-630.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-632.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TextDocumentContentChangeEvent"></a><span class="code-item" id=3278>TextDocumentContentChangeEvent.

## <a name="TextDocumentContentChangeEvent"></a><span class="code-item" id=3278>TextDocumentContentChangeEvent</span>

<div class="comment"><p>An event describing an individual change in the text of a <a href="#TextDocument">document</a>.</p>
</div>

#### Properties

<a name="TextDocumentContentChangeEvent.range"></a><span class="ts" id=3279 data-target="#details-3279" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a></span>
<div class="details collapse" id="details-3279">
<div class="comment"><p>The range that got replaced.</p>
</div>
</div>

<a name="TextDocumentContentChangeEvent.rangeLength"></a><span class="ts" id=3281 data-target="#details-3281" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">rangeLength</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-3281">
<div class="comment"><p>The length of the range that got replaced.</p>
</div>
</div>

<a name="TextDocumentContentChangeEvent.rangeOffset"></a><span class="ts" id=3280 data-target="#details-3280" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">rangeOffset</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-3280">
<div class="comment"><p>The offset of the range that got replaced.</p>
</div>
</div>

<a name="TextDocumentContentChangeEvent.text"></a><span class="ts" id=3282 data-target="#details-3282" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">text</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-3282">
<div class="comment"><p>The new text for the range.</p>
</div>
</div>

## <a name="TextDocumentContentProvider"></a><span class="code-item" id=497>TextDocumentContentProvider</span>

<div class="comment"><p>A text document content provider allows to add readonly documents
to the editor, such as source from a dll or generated html from md.</p>
<p>Content providers are <a href="#workspace.registerTextDocumentContentProvider">registered</a>
for a <a href="#Uri.scheme">uri-scheme</a>. When a uri with that scheme is to
be <a href="#workspace.openTextDocument">loaded</a> the content provider is
asked.</p>
</div>

#### Events

<a name="TextDocumentContentProvider.onDidChange"></a><span class="ts" id=498 data-target="#details-498" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChange</span><span>?</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#Uri">Uri</a>&gt;</span>
<div class="details collapse" id="details-498">
<div class="comment"><p>An event to signal a resource has changed.</p>
</div>
</div>

#### Methods
