---
title: "VS Code API: <a name=\"DiagnosticCollection\"></a><span class=\"code-item\" id=1781>DiagnosticCollection</span> (cont. 4)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"DiagnosticCollection\"></a><span class=\"code-item\" id=1781>DiagnosticCollection</span> (cont. 4)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-247.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-249.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DiagnosticCollection"></a><span class="code-item" id=1781>DiagnosticCollection</span> (cont. 4).

## <a name="DiagnosticCollection"></a><span class="code-item" id=1781>DiagnosticCollection</span> (cont. 4)

<a name="DiagnosticCollection.has"></a><span class="ts" id=1807 data-target="#details-1807" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">has</span><span>(</span><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a><span>)</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-1807">
<div class="comment"><p>Check if this collection contains diagnostics for a
given resource.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>A resource identifier.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">boolean</span></td><td><div class="comment"><p><code>true</code> if this collection has diagnostic for the given resource.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="DiagnosticCollection"></a><span class="code-item" id=1781>DiagnosticCollection</span> (cont. 5)

<a name="DiagnosticCollection.set"></a><span class="ts" id=1784 data-target="#details-1784" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">set</span><span>(</span><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a>, <span class="ident">diagnostics</span><span>: </span>readonly <a class="type-ref" href="#Diagnostic">Diagnostic</a>[]<span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-1784">
<div class="comment"><p>Assign diagnostics for given resource. Will replace
existing diagnostics for that resource.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>A resource identifier.</p>
</div></td></tr>
<tr><td><span class="ident">diagnostics</span><span>: </span>readonly <a class="type-ref" href="#Diagnostic">Diagnostic</a>[]</td><td><div class="comment"><p>Array of diagnostics or <code>undefined</code></p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
