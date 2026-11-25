---
title: "VS Code API: <a name=\"DiagnosticCollection\"></a><span class=\"code-item\" id=1781>DiagnosticCollection</span> (cont. 6)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"DiagnosticCollection\"></a><span class=\"code-item\" id=1781>DiagnosticCollection</span> (cont. 6)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-248.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-250.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DiagnosticCollection"></a><span class="code-item" id=1781>DiagnosticCollection</span> (cont. 6).

## <a name="DiagnosticCollection"></a><span class="code-item" id=1781>DiagnosticCollection</span> (cont. 6)

<a name="DiagnosticCollection.set"></a><span class="ts" id=1787 data-target="#details-1787" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">set</span><span>(</span><span class="ident">entries</span><span>: </span>ReadonlyArray&lt;[<a class="type-ref" href="#Uri">Uri</a>, readonly <a class="type-ref" href="#Diagnostic">Diagnostic</a>[] ]&gt;<span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-1787">
<div class="comment"><p>Replace diagnostics for multiple resources in this collection.</p>
<p> <em>Note</em> that multiple tuples of the same uri will be merged, e.g
<code>[ [file1, [d1] ], [file1, [d2] ]]</code> is equivalent to <code>[ [file1, [d1, d2] ]]</code>.
If a diagnostics item is <code>undefined</code> as in <code>[file1, undefined]</code>
all previous but not subsequent diagnostics are removed.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">entries</span><span>: </span>ReadonlyArray&lt;[<a class="type-ref" href="#Uri">Uri</a>, readonly <a class="type-ref" href="#Diagnostic">Diagnostic</a>[] ]&gt;</td><td><div class="comment"><p>An array of tuples, like <code>[ [file1, [d1, d2] ], [file2, [d3, d4, d5] ]]</code>, or <code>undefined</code>.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="DiagnosticRelatedInformation"></a><span class="code-item" id=1755>DiagnosticRelatedInformation</span>

<div class="comment"><p>Represents a related message and source code location for a diagnostic. This should be
used to point to code locations that cause or related to a diagnostics, e.g. when duplicating
a symbol in a scope.</p>
</div>

#### Constructors

<a name="DiagnosticRelatedInformation.DiagnosticRelatedInformation"></a><span class="ts" id=1757 data-target="#details-1757" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">DiagnosticRelatedInformation</span><span>(</span><span class="ident">location</span><span>: </span><a class="type-ref" href="#Location">Location</a>, <span class="ident">message</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#DiagnosticRelatedInformation">DiagnosticRelatedInformation</a></span>
<div class="details collapse" id="details-1757">
<div class="comment"><p>Creates a new related diagnostic information object.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">location</span><span>: </span><a class="type-ref" href="#Location">Location</a></td><td><div class="comment"><p>The location.</p>
</div></td></tr>
<tr><td><span class="ident">message</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The message.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#DiagnosticRelatedInformation">DiagnosticRelatedInformation</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties
