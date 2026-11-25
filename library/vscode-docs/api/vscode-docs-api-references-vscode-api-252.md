---
title: "VS Code API: <a name=\"Disposable\"></a><span class=\"code-item\" id=453>Disposable</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"Disposable\"></a><span class=\"code-item\" id=453>Disposable</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-251.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-253.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="Disposable"></a><span class="code-item" id=453>Disposable</span> (cont. 1).

## <a name="Disposable"></a><span class="code-item" id=453>Disposable</span> (cont. 1)

<a name="Disposable.Disposable"></a><span class="ts" id=462 data-target="#details-462" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Disposable</span><span>(</span><span class="ident">callOnDispose</span><span>: </span>() =&gt; <span class="type-intrinsic">any</span><span>)</span><span>: </span><a class="type-ref" href="#Disposable">Disposable</a></span>
<div class="details collapse" id="details-462">
<div class="comment"><p>Creates a new disposable that calls the provided function
on dispose.</p>
<p><em>Note</em> that an asynchronous function is not awaited.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">callOnDispose</span><span>: </span>() =&gt; <span class="type-intrinsic">any</span></td><td><div class="comment"><p>Function that disposes something.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Disposable">Disposable</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Methods

<a name="Disposable.dispose"></a><span class="ts" id=467 data-target="#details-467" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">dispose</span><span>(</span><span>)</span><span>: </span><span class="type-intrinsic">any</span></span>
<div class="details collapse" id="details-467">
<div class="comment"><p>Dispose this object.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">any</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="DocumentColorProvider"></a><span class="code-item" id=1386>DocumentColorProvider</span>

<div class="comment"><p>The document color provider defines the contract between extensions and feature of
picking and modifying colors in the editor.</p>
</div>

#### Methods

<a name="DocumentColorProvider.provideColorPresentations"></a><span class="ts" id=1392 data-target="#details-1392" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">provideColorPresentations</span><span>(</span><span class="ident">color</span><span>: </span><a class="type-ref" href="#Color">Color</a>, <span class="ident">context</span><span>: </span>{document: <a class="type-ref" href="#TextDocument">TextDocument</a>, range: <a class="type-ref" href="#Range">Range</a>}, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#ColorPresentation">ColorPresentation</a>[]&gt;</span>
<div class="details collapse" id="details-1392">
<div class="comment"><p>Provide <a href="#ColorPresentation">representations</a> for a color.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">color</span><span>: </span><a class="type-ref" href="#Color">Color</a></td><td><div class="comment"><p>The color to show and insert.</p>
</div></td></tr>
<tr><td><span class="ident">context</span><span>: </span>{document: <a class="type-ref" href="#TextDocument">TextDocument</a>, range: <a class="type-ref" href="#Range">Range</a>}</td><td><div class="comment"><p>A context object with additional information</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
