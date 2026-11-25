---
title: "VS Code API: <a name=\"Diagnostic\"></a><span class=\"code-item\" id=1765>Diagnostic</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"Diagnostic\"></a><span class=\"code-item\" id=1765>Diagnostic</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-243.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-245.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="Diagnostic"></a><span class="code-item" id=1765>Diagnostic</span>.

## <a name="Diagnostic"></a><span class="code-item" id=1765>Diagnostic</span>

<div class="comment"><p>Represents a diagnostic, such as a compiler error or warning. Diagnostic objects
are only valid in the scope of a file.</p>
</div>

#### Constructors

<a name="Diagnostic.Diagnostic"></a><span class="ts" id=1767 data-target="#details-1767" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Diagnostic</span><span>(</span><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a>, <span class="ident">message</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">severity</span><span>?</span><span>: </span><a class="type-ref" href="#DiagnosticSeverity">DiagnosticSeverity</a><span>)</span><span>: </span><a class="type-ref" href="#Diagnostic">Diagnostic</a></span>
<div class="details collapse" id="details-1767">
<div class="comment"><p>Creates a new diagnostic object.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a></td><td><div class="comment"><p>The range to which this diagnostic applies.</p>
</div></td></tr>
<tr><td><span class="ident">message</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The human-readable message.</p>
</div></td></tr>
<tr><td><span class="ident">severity</span><span>?</span><span>: </span><a class="type-ref" href="#DiagnosticSeverity">DiagnosticSeverity</a></td><td><div class="comment"><p>The severity, default is <a href="#DiagnosticSeverity.Error">error</a>.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Diagnostic">Diagnostic</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

## <a name="Diagnostic"></a><span class="code-item" id=1765>Diagnostic</span> (cont. 1)

<a name="Diagnostic.code"></a><span class="ts" id=1775 data-target="#details-1775" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">code</span><span>?</span><span>: </span><span class="type-intrinsic">string</span> &#124; <span class="type-intrinsic">number</span> &#124; {target: <a class="type-ref" href="#Uri">Uri</a>, value: <span class="type-intrinsic">string</span> &#124; <span class="type-intrinsic">number</span>}</span>
<div class="details collapse" id="details-1775">
<div class="comment"><p>A code or identifier for this diagnostic.
Should be used for later processing, e.g. when providing <a href="#CodeActionContext">code actions</a>.</p>
</div>
</div>

<a name="Diagnostic.message"></a><span class="ts" id=1772 data-target="#details-1772" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">message</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-1772">
<div class="comment"><p>The human-readable message.</p>
</div>
</div>

<a name="Diagnostic.range"></a><span class="ts" id=1771 data-target="#details-1771" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a></span>
<div class="details collapse" id="details-1771">
<div class="comment"><p>The range to which this diagnostic applies.</p>
</div>
</div>
