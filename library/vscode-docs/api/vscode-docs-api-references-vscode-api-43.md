---
title: "VS Code API: languages (cont. 29)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: languages (cont. 29)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-42.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-44.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: languages (cont. 29).

## languages (cont. 29)

<a name="languages.registerDocumentPasteEditProvider"></a><span class="ts" id=3707 data-target="#details-3707" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">registerDocumentPasteEditProvider</span><span>(</span><span class="ident">selector</span><span>: </span><a class="type-ref" href="#DocumentSelector">DocumentSelector</a>, <span class="ident">provider</span><span>: </span><a class="type-ref" href="#DocumentPasteEditProvider&amp;lt;T&amp;gt;">DocumentPasteEditProvider</a>, <span class="ident">metadata</span><span>: </span><a class="type-ref" href="#DocumentPasteProviderMetadata">DocumentPasteProviderMetadata</a><span>)</span><span>: </span><a class="type-ref" href="#Disposable">Disposable</a></span>
<div class="details collapse" id="details-3707">
<div class="comment"><p>Registers a new <a href="#DocumentPasteEditProvider">DocumentPasteEditProvider</a>.</p>
<p>Multiple providers can be registered for a language. All registered providers for a language will be invoked
for copy and paste operations based on their handled mimetypes as specified by the <a href="#DocumentPasteProviderMetadata">DocumentPasteProviderMetadata</a>.</p>
<p>For <a href="#DocumentPasteEditProvider.prepareDocumentPaste">copy operations</a>, changes to the <a href="#DataTransfer">DataTransfer</a>
made by each provider will be merged into a single <a href="#DataTransfer">DataTransfer</a> that is used to populate the clipboard.</p>
<p>For [DocumentPasteEditProvider.providerDocumentPasteEdits paste operations](#DocumentPasteEditProvider.providerDocumentPasteEdits paste operations), each provider will be invoked
and can return one or more <a href="#DocumentPasteEdit">DocumentPasteEdits</a>. The edits are sorted using
the <a href="#DocumentPasteEdit.yieldTo">DocumentPasteEdit.yieldTo</a> property. By default the first edit will be applied
and the rest of the edits will be shown to the user as selectable paste options in the paste widget.</p>
</div>

## languages (cont. 30)

<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">selector</span><span>: </span><a class="type-ref" href="#DocumentSelector">DocumentSelector</a></td><td><div class="comment"><p>A selector that defines the documents this provider applies to.</p>
</div></td></tr>
<tr><td><span class="ident">provider</span><span>: </span><a class="type-ref" href="#DocumentPasteEditProvider&amp;lt;T&amp;gt;">DocumentPasteEditProvider</a></td><td><div class="comment"><p>A paste editor provider.</p>
</div></td></tr>
<tr><td><span class="ident">metadata</span><span>: </span><a class="type-ref" href="#DocumentPasteProviderMetadata">DocumentPasteProviderMetadata</a></td><td><div class="comment"><p>Additional metadata about the provider.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Disposable">Disposable</a></td><td><div class="comment"><p>A <a href="#Disposable">Disposable</a> that unregisters this provider when disposed of.</p>
</div></td></tr>
</table>
</div>
</div>
