---
title: "VS Code API: languages (cont. 37)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: languages (cont. 37)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-46.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-48.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: languages (cont. 37).

## languages (cont. 37)

<a name="languages.registerDocumentSymbolProvider"></a><span class="ts" id=3621 data-target="#details-3621" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">registerDocumentSymbolProvider</span><span>(</span><span class="ident">selector</span><span>: </span><a class="type-ref" href="#DocumentSelector">DocumentSelector</a>, <span class="ident">provider</span><span>: </span><a class="type-ref" href="#DocumentSymbolProvider">DocumentSymbolProvider</a>, <span class="ident">metaData</span><span>?</span><span>: </span><a class="type-ref" href="#DocumentSymbolProviderMetadata">DocumentSymbolProviderMetadata</a><span>)</span><span>: </span><a class="type-ref" href="#Disposable">Disposable</a></span>
<div class="details collapse" id="details-3621">
<div class="comment"><p>Register a document symbol provider.</p>
<p>Multiple providers can be registered for a language. In that case providers are asked in
parallel and the results are merged. A failing provider (rejected promise or exception) will
not cause a failure of the whole operation.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">selector</span><span>: </span><a class="type-ref" href="#DocumentSelector">DocumentSelector</a></td><td><div class="comment"><p>A selector that defines the documents this provider is applicable to.</p>
</div></td></tr>
<tr><td><span class="ident">provider</span><span>: </span><a class="type-ref" href="#DocumentSymbolProvider">DocumentSymbolProvider</a></td><td><div class="comment"><p>A document symbol provider.</p>
</div></td></tr>
<tr><td><span class="ident">metaData</span><span>?</span><span>: </span><a class="type-ref" href="#DocumentSymbolProviderMetadata">DocumentSymbolProviderMetadata</a></td><td><div class="comment"><p>metadata about the provider</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>

## languages (cont. 38)

<tr><td><a class="type-ref" href="#Disposable">Disposable</a></td><td><div class="comment"><p>A <a href="#Disposable">Disposable</a> that unregisters this provider when being disposed.</p>
</div></td></tr>
</table>
</div>
</div>

## languages (cont. 39)

<a name="languages.registerEvaluatableExpressionProvider"></a><span class="ts" id=3609 data-target="#details-3609" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">registerEvaluatableExpressionProvider</span><span>(</span><span class="ident">selector</span><span>: </span><a class="type-ref" href="#DocumentSelector">DocumentSelector</a>, <span class="ident">provider</span><span>: </span><a class="type-ref" href="#EvaluatableExpressionProvider">EvaluatableExpressionProvider</a><span>)</span><span>: </span><a class="type-ref" href="#Disposable">Disposable</a></span>
<div class="details collapse" id="details-3609">
<div class="comment"><p>Register a provider that locates evaluatable expressions in text documents.
The editor will evaluate the expression in the active debug session and will show the result in the debug hover.</p>
<p>If multiple providers are registered for a language an arbitrary provider will be used.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">selector</span><span>: </span><a class="type-ref" href="#DocumentSelector">DocumentSelector</a></td><td><div class="comment"><p>A selector that defines the documents this provider is applicable to.</p>
</div></td></tr>
<tr><td><span class="ident">provider</span><span>: </span><a class="type-ref" href="#EvaluatableExpressionProvider">EvaluatableExpressionProvider</a></td><td><div class="comment"><p>An evaluatable expression provider.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Disposable">Disposable</a></td><td><div class="comment"><p>A <a href="#Disposable">Disposable</a> that unregisters this provider when being disposed.</p>
</div></td></tr>
</table>
</div>
</div>
