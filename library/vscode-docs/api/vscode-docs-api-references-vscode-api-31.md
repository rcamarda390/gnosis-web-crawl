---
title: "VS Code API: languages (cont. 3)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: languages (cont. 3)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-30.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-32.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: languages (cont. 3).

## languages (cont. 3)

<a name="languages.createLanguageStatusItem"></a><span class="ts" id=3567 data-target="#details-3567" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">createLanguageStatusItem</span><span>(</span><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">selector</span><span>: </span><a class="type-ref" href="#DocumentSelector">DocumentSelector</a><span>)</span><span>: </span><a class="type-ref" href="#LanguageStatusItem">LanguageStatusItem</a></span>
<div class="details collapse" id="details-3567">
<div class="comment"><p>Creates a new <a href="#LanguageStatusItem">language status item</a>.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The identifier of the item.</p>
</div></td></tr>
<tr><td><span class="ident">selector</span><span>: </span><a class="type-ref" href="#DocumentSelector">DocumentSelector</a></td><td><div class="comment"><p>The document selector that defines for what editors the item shows.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#LanguageStatusItem">LanguageStatusItem</a></td><td><div class="comment"><p>A new language status item.</p>
</div></td></tr>
</table>
</div>
</div>

## languages (cont. 4)

<a name="languages.getDiagnostics"></a><span class="ts" id=3560 data-target="#details-3560" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">getDiagnostics</span><span>(</span><span class="ident">resource</span><span>: </span><a class="type-ref" href="#Uri">Uri</a><span>)</span><span>: </span><a class="type-ref" href="#Diagnostic">Diagnostic</a>[]</span>
<div class="details collapse" id="details-3560">
<div class="comment"><p>Get all diagnostics for a given resource.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">resource</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>A resource</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Diagnostic">Diagnostic</a>[]</td><td><div class="comment"><p>An array of <a href="#Diagnostic">diagnostics</a> objects or an empty array.</p>
</div></td></tr>
</table>
</div>
</div>

<a name="languages.getDiagnostics"></a><span class="ts" id=3562 data-target="#details-3562" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">getDiagnostics</span><span>(</span><span>)</span><span>: </span>Array&lt;[<a class="type-ref" href="#Uri">Uri</a>, <a class="type-ref" href="#Diagnostic">Diagnostic</a>[] ]&gt;</span>
<div class="details collapse" id="details-3562">
<div class="comment"><p>Get all diagnostics.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td>Array&lt;[<a class="type-ref" href="#Uri">Uri</a>, <a class="type-ref" href="#Diagnostic">Diagnostic</a>[] ]&gt;</td><td><div class="comment"><p>An array of uri-diagnostics tuples or an empty array.</p>
</div></td></tr>
</table>
</div>
</div>
