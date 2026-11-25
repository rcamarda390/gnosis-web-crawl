---
title: "VS Code API: languages (cont. 22)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: languages (cont. 22)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-39.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-41.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: languages (cont. 22).

## languages (cont. 22)

<a name="languages.registerDefinitionProvider"></a><span class="ts" id=3589 data-target="#details-3589" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">registerDefinitionProvider</span><span>(</span><span class="ident">selector</span><span>: </span><a class="type-ref" href="#DocumentSelector">DocumentSelector</a>, <span class="ident">provider</span><span>: </span><a class="type-ref" href="#DefinitionProvider">DefinitionProvider</a><span>)</span><span>: </span><a class="type-ref" href="#Disposable">Disposable</a></span>
<div class="details collapse" id="details-3589">
<div class="comment"><p>Register a definition provider.</p>
<p>Multiple providers can be registered for a language. In that case providers are asked in
parallel and the results are merged. A failing provider (rejected promise or exception) will
not cause a failure of the whole operation.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">selector</span><span>: </span><a class="type-ref" href="#DocumentSelector">DocumentSelector</a></td><td><div class="comment"><p>A selector that defines the documents this provider is applicable to.</p>
</div></td></tr>
<tr><td><span class="ident">provider</span><span>: </span><a class="type-ref" href="#DefinitionProvider">DefinitionProvider</a></td><td><div class="comment"><p>A definition provider.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Disposable">Disposable</a></td><td><div class="comment"><p>A <a href="#Disposable">Disposable</a> that unregisters this provider when being disposed.</p>
</div></td></tr>
</table>
</div>
</div>

## languages (cont. 23)

<a name="languages.registerDocumentDropEditProvider"></a><span class="ts" id=3702 data-target="#details-3702" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">registerDocumentDropEditProvider</span><span>(</span><span class="ident">selector</span><span>: </span><a class="type-ref" href="#DocumentSelector">DocumentSelector</a>, <span class="ident">provider</span><span>: </span><a class="type-ref" href="#DocumentDropEditProvider&amp;lt;T&amp;gt;">DocumentDropEditProvider</a>, <span class="ident">metadata</span><span>?</span><span>: </span><a class="type-ref" href="#DocumentDropEditProviderMetadata">DocumentDropEditProviderMetadata</a><span>)</span><span>: </span><a class="type-ref" href="#Disposable">Disposable</a></span>
<div class="details collapse" id="details-3702">
<div class="comment"><p>Registers a new <a href="#DocumentDropEditProvider">DocumentDropEditProvider</a>.</p>
<p>Multiple drop providers can be registered for a language. When dropping content into an editor, all
registered providers for the editor&#39;s language will be invoked based on the mimetypes they handle
as specified by their <a href="#DocumentDropEditProviderMetadata">DocumentDropEditProviderMetadata</a>.</p>
<p>Each provider can return one or more <a href="#DocumentDropEdit">DocumentDropEdits</a>. The edits are sorted
using the <a href="#DocumentDropEdit.yieldTo">DocumentDropEdit.yieldTo</a> property. By default the first edit will be applied. If there
are any additional edits, these will be shown to the user as selectable drop options in the drop widget.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">selector</span><span>: </span><a class="type-ref" href="#DocumentSelector">DocumentSelector</a></td><td><div class="comment"><p>A selector that defines the documents this provider applies to.</p>
</div></td></tr>
