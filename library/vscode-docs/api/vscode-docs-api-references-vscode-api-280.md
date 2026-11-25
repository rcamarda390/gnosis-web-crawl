---
title: "VS Code API: <a name=\"DocumentSymbol\"></a><span class=\"code-item\" id=851>DocumentSymbol</span> (cont. 3)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"DocumentSymbol\"></a><span class=\"code-item\" id=851>DocumentSymbol</span> (cont. 3)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-279.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-281.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DocumentSymbol"></a><span class="code-item" id=851>DocumentSymbol</span> (cont. 3).

## <a name="DocumentSymbol"></a><span class="code-item" id=851>DocumentSymbol</span> (cont. 3)

<a name="DocumentSymbol.range"></a><span class="ts" id=863 data-target="#details-863" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a></span>
<div class="details collapse" id="details-863">
<div class="comment"><p>The range enclosing this symbol not including leading/trailing whitespace but everything else, e.g. comments and code.</p>
</div>
</div>

<a name="DocumentSymbol.selectionRange"></a><span class="ts" id=864 data-target="#details-864" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">selectionRange</span><span>: </span><a class="type-ref" href="#Range">Range</a></span>
<div class="details collapse" id="details-864">
<div class="comment"><p>The range that should be selected and reveal when this symbol is being picked, e.g. the name of a function.
Must be contained by the <a href="#DocumentSymbol.range">range</a>.</p>
</div>
</div>

<a name="DocumentSymbol.tags"></a><span class="ts" id=862 data-target="#details-862" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">tags</span><span>?</span><span>: </span>readonly <a class="type-ref" href="#SymbolTag">SymbolTag</a>[]</span>
<div class="details collapse" id="details-862">
<div class="comment"><p>Tags for this symbol.</p>
</div>
</div>

## <a name="DocumentSymbolProvider"></a><span class="code-item" id=866>DocumentSymbolProvider</span>

<div class="comment"><p>The document symbol provider interface defines the contract between extensions and
the <a href="https://code.visualstudio.com/docs/editor/editingevolved#_go-to-symbol">go to symbol</a>-feature.</p>
</div>

#### Methods

## <a name="DocumentSymbolProvider"></a><span class="code-item" id=866>DocumentSymbolProvider</span> (cont. 1)

<a name="DocumentSymbolProvider.provideDocumentSymbols"></a><span class="ts" id=868 data-target="#details-868" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">provideDocumentSymbols</span><span>(</span><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#DocumentSymbol">DocumentSymbol</a>[] &#124; <a class="type-ref" href="#SymbolInformation">SymbolInformation</a>[]&gt;</span>
<div class="details collapse" id="details-868">
<div class="comment"><p>Provide symbol information for the given document.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a></td><td><div class="comment"><p>The document in which the command was invoked.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#DocumentSymbol">DocumentSymbol</a>[] &#124; <a class="type-ref" href="#SymbolInformation">SymbolInformation</a>[]&gt;</td><td><div class="comment"><p>An array of document highlights or a thenable that resolves to such. The lack of a result can be
signaled by returning <code>undefined</code>, <code>null</code>, or an empty array.</p>
</div></td></tr>
</table>
</div>
</div>
