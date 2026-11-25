---
title: "VS Code API: <a name=\"SelectionRangeProvider\"></a><span class=\"code-item\" id=1463>SelectionRangeProvider</span> (cont. 1"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"SelectionRangeProvider\"></a><span class=\"code-item\" id=1463>SelectionRangeProvider</span> (cont. 1."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-507.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-509.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="SelectionRangeProvider"></a><span class="code-item" id=1463>SelectionRangeProvider</span> (cont. 1.

## <a name="SelectionRangeProvider"></a><span class="code-item" id=1463>SelectionRangeProvider</span> (cont. 1)

<a name="SelectionRangeProvider.provideSelectionRanges"></a><span class="ts" id=1465 data-target="#details-1465" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">provideSelectionRanges</span><span>(</span><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a>, <span class="ident">positions</span><span>: </span>readonly <a class="type-ref" href="#Position">Position</a>[], <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#SelectionRange">SelectionRange</a>[]&gt;</span>
<div class="details collapse" id="details-1465">
<div class="comment"><p>Provide selection ranges for the given positions.</p>
<p>Selection ranges should be computed individually and independent for each position. The editor will merge
and deduplicate ranges but providers must return hierarchies of selection ranges so that a range
is <a href="#Range.contains">contained</a> by its parent.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a></td><td><div class="comment"><p>The document in which the command was invoked.</p>
</div></td></tr>
<tr><td><span class="ident">positions</span><span>: </span>readonly <a class="type-ref" href="#Position">Position</a>[]</td><td><div class="comment"><p>The positions at which the command was invoked.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>

## <a name="SelectionRangeProvider"></a><span class="code-item" id=1463>SelectionRangeProvider</span> (cont. 2)

<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#SelectionRange">SelectionRange</a>[]&gt;</td><td><div class="comment"><p>Selection ranges or a thenable that resolves to such. The lack of a result can be
signaled by returning <code>undefined</code> or <code>null</code>.</p>
</div></td></tr>
</table>
</div>
</div>
