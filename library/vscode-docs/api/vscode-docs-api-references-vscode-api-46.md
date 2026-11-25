---
title: "VS Code API: languages (cont. 35)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: languages (cont. 35)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-45.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-47.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: languages (cont. 35).

## languages (cont. 35)

<a name="languages.registerDocumentSemanticTokensProvider"></a><span class="ts" id=3637 data-target="#details-3637" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">registerDocumentSemanticTokensProvider</span><span>(</span><span class="ident">selector</span><span>: </span><a class="type-ref" href="#DocumentSelector">DocumentSelector</a>, <span class="ident">provider</span><span>: </span><a class="type-ref" href="#DocumentSemanticTokensProvider">DocumentSemanticTokensProvider</a>, <span class="ident">legend</span><span>: </span><a class="type-ref" href="#SemanticTokensLegend">SemanticTokensLegend</a><span>)</span><span>: </span><a class="type-ref" href="#Disposable">Disposable</a></span>
<div class="details collapse" id="details-3637">
<div class="comment"><p>Register a semantic tokens provider for a whole document.</p>
<p>Multiple providers can be registered for a language. In that case providers are sorted
by their <a href="#languages.match">score</a> and the best-matching provider is used. Failure
of the selected provider will cause a failure of the whole operation.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">selector</span><span>: </span><a class="type-ref" href="#DocumentSelector">DocumentSelector</a></td><td><div class="comment"><p>A selector that defines the documents this provider is applicable to.</p>
</div></td></tr>
<tr><td><span class="ident">provider</span><span>: </span><a class="type-ref" href="#DocumentSemanticTokensProvider">DocumentSemanticTokensProvider</a></td><td><div class="comment"><p>A document semantic tokens provider.</p>
</div></td></tr>
<tr><td><span class="ident">legend</span><span>: </span><a class="type-ref" href="#SemanticTokensLegend">SemanticTokensLegend</a></td><td><div class="comment"></div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>

## languages (cont. 36)

<tr><td><a class="type-ref" href="#Disposable">Disposable</a></td><td><div class="comment"><p>A <a href="#Disposable">Disposable</a> that unregisters this provider when being disposed.</p>
</div></td></tr>
</table>
</div>
</div>
