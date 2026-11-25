---
title: "VS Code API: <a name=\"DocumentDropEditProviderMetadata\"></a><span class=\"code-item\" id=1596>DocumentDropEditProviderMeta"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"DocumentDropEditProviderMetadata\"></a><span class=\"code-item\" id=1596>DocumentDropEditProviderMeta."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-256.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-258.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DocumentDropEditProviderMetadata"></a><span class="code-item" id=1596>DocumentDropEditProviderMeta.

## <a name="DocumentDropEditProviderMetadata"></a><span class="code-item" id=1596>DocumentDropEditProviderMetadata</span> (cont. 1)

<a name="DocumentDropEditProviderMetadata.providedDropEditKinds"></a><span class="ts" id=1597 data-target="#details-1597" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">providedDropEditKinds</span><span>?</span><span>: </span>readonly <a class="type-ref" href="#DocumentDropOrPasteEditKind">DocumentDropOrPasteEditKind</a>[]</span>
<div class="details collapse" id="details-1597">
<div class="comment"><p>List of <a href="#DocumentDropOrPasteEditKind">kinds</a> that the provider may return in <a href="#DocumentDropEditProvider.provideDocumentDropEdits">provideDocumentDropEdits</a>.</p>
<p>This is used to filter out providers when a specific <a href="#DocumentDropOrPasteEditKind">kind</a> of edit is requested.</p>
</div>
</div>

## <a name="DocumentDropOrPasteEditKind"></a><span class="code-item" id=1556>DocumentDropOrPasteEditKind</span>

<div class="comment"><p>Identifies a <a href="#DocumentDropEdit">DocumentDropEdit</a> or <a href="#DocumentPasteEdit">DocumentPasteEdit</a></p>
</div>

#### Static

<a name="DocumentDropOrPasteEditKind.Empty"></a><span class="ts" id=1557 data-target="#details-1557" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Empty</span><span>: </span><a class="type-ref" href="#DocumentDropOrPasteEditKind">DocumentDropOrPasteEditKind</a></span>
<div class="details collapse" id="details-1557">
</div>

<a name="DocumentDropOrPasteEditKind.Text"></a><span class="ts" id=1558 data-target="#details-1558" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Text</span><span>: </span><a class="type-ref" href="#DocumentDropOrPasteEditKind">DocumentDropOrPasteEditKind</a></span>
<div class="details collapse" id="details-1558">
<div class="comment"><p>The root kind for basic text edits.</p>
<p>This kind should be used for edits that insert basic text into the document. A good example of this is
an edit that pastes the clipboard text while also updating imports in the file based on the pasted text.
For this we could use a kind such as <code>text.updateImports.someLanguageId</code>.</p>
<p>Even though most drop/paste edits ultimately insert text, you should not use <a href="#DocumentDropOrPasteEditKind.Text">Text</a> as the base kind
for every edit as this is redundant. Instead a more specific kind that describes the type of content being
inserted should be used instead. For example, if the edit adds a Markdown link, use <code>markdown.link</code> since even
though the content being inserted is text, it&#39;s more important to know that the edit inserts Markdown syntax.</p>
</div>
</div>

## <a name="DocumentDropOrPasteEditKind"></a><span class="code-item" id=1556>DocumentDropOrPasteEditKind</span> (cont. 1)

<a name="DocumentDropOrPasteEditKind.TextUpdateImports"></a><span class="ts" id=1559 data-target="#details-1559" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">TextUpdateImports</span><span>: </span><a class="type-ref" href="#DocumentDropOrPasteEditKind">DocumentDropOrPasteEditKind</a></span>
<div class="details collapse" id="details-1559">
<div class="comment"><p>Root kind for edits that update imports in a document in addition to inserting text.</p>
</div>
</div>

#### Properties

<a name="DocumentDropOrPasteEditKind.value"></a><span class="ts" id=1563 data-target="#details-1563" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-1563">
<div class="comment"><p>The raw string value of the kind.</p>
</div>
</div>

#### Methods
