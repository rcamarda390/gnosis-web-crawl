---
title: "VS Code API: <a name=\"DocumentPasteProviderMetadata\"></a><span class=\"code-item\" id=1635>DocumentPasteProviderMetadata</"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"DocumentPasteProviderMetadata\"></a><span class=\"code-item\" id=1635>DocumentPasteProviderMetadata</."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-270.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-272.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DocumentPasteProviderMetadata"></a><span class="code-item" id=1635>DocumentPasteProviderMetadata</.

## <a name="DocumentPasteProviderMetadata"></a><span class="code-item" id=1635>DocumentPasteProviderMetadata</span>

<div class="comment"><p>Provides additional metadata about how a <a href="#DocumentPasteEditProvider">DocumentPasteEditProvider</a> works.</p>
</div>

#### Properties

<a name="DocumentPasteProviderMetadata.copyMimeTypes"></a><span class="ts" id=1637 data-target="#details-1637" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">copyMimeTypes</span><span>?</span><span>: </span>readonly <span class="type-intrinsic">string</span>[]</span>
<div class="details collapse" id="details-1637">
<div class="comment"><p>Mime types that <a href="#DocumentPasteEditProvider.prepareDocumentPaste">prepareDocumentPaste</a> may add on copy.</p>
</div>
</div>

<a name="DocumentPasteProviderMetadata.pasteMimeTypes"></a><span class="ts" id=1638 data-target="#details-1638" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">pasteMimeTypes</span><span>?</span><span>: </span>readonly <span class="type-intrinsic">string</span>[]</span>
<div class="details collapse" id="details-1638">
<div class="comment"><p>Mime types that <a href="#DocumentPasteEditProvider.provideDocumentPasteEdits">provideDocumentPasteEdits</a> should be invoked for.</p>
<p>This can either be an exact mime type such as <code>image/png</code>, or a wildcard pattern such as <code>image/*</code>.</p>
<p>Use <code>text/uri-list</code> for resources dropped from the explorer or other tree views in the workbench.</p>
<p>Use <code>files</code> to indicate that the provider should be invoked if any <a href="#DataTransferFile">files</a> are present in the <a href="#DataTransfer">DataTransfer</a>.
Note that <a href="#DataTransferFile">DataTransferFile</a> entries are only created when pasting content from outside the editor, such as
from the operating system.</p>
</div>
</div>

## <a name="DocumentPasteProviderMetadata"></a><span class="code-item" id=1635>DocumentPasteProviderMetadata</span> (cont. 1)

<a name="DocumentPasteProviderMetadata.providedPasteEditKinds"></a><span class="ts" id=1636 data-target="#details-1636" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">providedPasteEditKinds</span><span>: </span>readonly <a class="type-ref" href="#DocumentDropOrPasteEditKind">DocumentDropOrPasteEditKind</a>[]</span>
<div class="details collapse" id="details-1636">
<div class="comment"><p>List of <a href="#DocumentDropOrPasteEditKind">kinds</a> that the provider may return in <a href="#DocumentPasteEditProvider.provideDocumentPasteEdits">provideDocumentPasteEdits</a>.</p>
<p>This is used to filter out providers when a specific <a href="#DocumentDropOrPasteEditKind">kind</a> of edit is requested.</p>
</div>
</div>

## <a name="DocumentPasteTriggerKind"></a><span class="code-item" id=1599>DocumentPasteTriggerKind</span>

<div class="comment"><p>The reason why paste edits were requested.</p>
</div>

#### Enumeration Members

<a name="DocumentPasteTriggerKind.Automatic"></a><span class="ts" id=1600 data-target="#details-1600" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Automatic</span><span>: </span><span class="type-literal">0</span></span>
<div class="details collapse" id="details-1600">
<div class="comment"><p>Pasting was requested as part of a normal paste operation.</p>
</div>
</div>

<a name="DocumentPasteTriggerKind.PasteAs"></a><span class="ts" id=1601 data-target="#details-1601" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">PasteAs</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-1601">
<div class="comment"><p>Pasting was requested by the user with the <code>paste as</code> command.</p>
</div>
</div>

## <a name="DocumentRangeFormattingEditProvider"></a><span class="code-item" id=1165>DocumentRangeFormattingEditProvider</span>

<div class="comment"><p>The document formatting provider interface defines the contract between extensions and
the formatting-feature.</p>
</div>

#### Methods
