---
title: "VS Code API: languages (cont. 44)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: languages (cont. 44)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-49.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-51.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: languages (cont. 44).

## languages (cont. 44)

<a name="languages.registerInlineCompletionItemProvider"></a><span class="ts" id=3576 data-target="#details-3576" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">registerInlineCompletionItemProvider</span><span>(</span><span class="ident">selector</span><span>: </span><a class="type-ref" href="#DocumentSelector">DocumentSelector</a>, <span class="ident">provider</span><span>: </span><a class="type-ref" href="#InlineCompletionItemProvider">InlineCompletionItemProvider</a><span>)</span><span>: </span><a class="type-ref" href="#Disposable">Disposable</a></span>
<div class="details collapse" id="details-3576">
<div class="comment"><p>Registers an inline completion provider.</p>
<p>Multiple providers can be registered for a language. In that case providers are asked in
parallel and the results are merged. A failing provider (rejected promise or exception) will
not cause a failure of the whole operation.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">selector</span><span>: </span><a class="type-ref" href="#DocumentSelector">DocumentSelector</a></td><td><div class="comment"><p>A selector that defines the documents this provider is applicable to.</p>
</div></td></tr>
<tr><td><span class="ident">provider</span><span>: </span><a class="type-ref" href="#InlineCompletionItemProvider">InlineCompletionItemProvider</a></td><td><div class="comment"><p>An inline completion provider.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Disposable">Disposable</a></td><td><div class="comment"><p>A <a href="#Disposable">Disposable</a> that unregisters this provider when being disposed.</p>
</div></td></tr>
</table>
</div>
</div>

## languages (cont. 45)

<a name="languages.registerInlineValuesProvider"></a><span class="ts" id=3613 data-target="#details-3613" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">registerInlineValuesProvider</span><span>(</span><span class="ident">selector</span><span>: </span><a class="type-ref" href="#DocumentSelector">DocumentSelector</a>, <span class="ident">provider</span><span>: </span><a class="type-ref" href="#InlineValuesProvider">InlineValuesProvider</a><span>)</span><span>: </span><a class="type-ref" href="#Disposable">Disposable</a></span>
<div class="details collapse" id="details-3613">
<div class="comment"><p>Register a provider that returns data for the debugger&#39;s &#39;inline value&#39; feature.
Whenever the generic debugger has stopped in a source file, providers registered for the language of the file
are called to return textual data that will be shown in the editor at the end of lines.</p>
<p>Multiple providers can be registered for a language. In that case providers are asked in
parallel and the results are merged. A failing provider (rejected promise or exception) will
not cause a failure of the whole operation.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">selector</span><span>: </span><a class="type-ref" href="#DocumentSelector">DocumentSelector</a></td><td><div class="comment"><p>A selector that defines the documents this provider is applicable to.</p>
</div></td></tr>
<tr><td><span class="ident">provider</span><span>: </span><a class="type-ref" href="#InlineValuesProvider">InlineValuesProvider</a></td><td><div class="comment"><p>An inline values provider.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>

## languages (cont. 46)

<tr><td><a class="type-ref" href="#Disposable">Disposable</a></td><td><div class="comment"><p>A <a href="#Disposable">Disposable</a> that unregisters this provider when being disposed.</p>
</div></td></tr>
</table>
</div>
</div>
