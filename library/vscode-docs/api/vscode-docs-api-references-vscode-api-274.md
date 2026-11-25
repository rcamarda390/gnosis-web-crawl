---
title: "VS Code API: <a name=\"DocumentRangeSemanticTokensProvider\"></a><span class=\"code-item\" id=1147>DocumentRangeSemanticToke"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"DocumentRangeSemanticTokensProvider\"></a><span class=\"code-item\" id=1147>DocumentRangeSemanticToke."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-273.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-275.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DocumentRangeSemanticTokensProvider"></a><span class="code-item" id=1147>DocumentRangeSemanticToke.

## <a name="DocumentRangeSemanticTokensProvider"></a><span class="code-item" id=1147>DocumentRangeSemanticTokensProvider</span> (cont. 1)

<a name="DocumentRangeSemanticTokensProvider.provideDocumentRangeSemanticTokens"></a><span class="ts" id=1150 data-target="#details-1150" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">provideDocumentRangeSemanticTokens</span><span>(</span><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a>, <span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#SemanticTokens">SemanticTokens</a>&gt;</span>
<div class="details collapse" id="details-1150">
<div class="comment"><p><em>See also</em>
<a href="#DocumentSemanticTokensProvider.provideDocumentSemanticTokens">provideDocumentSemanticTokens</a>.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a></td><td><div class="comment"></div></td></tr>
<tr><td><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a></td><td><div class="comment"></div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"></div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#SemanticTokens">SemanticTokens</a>&gt;</td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="DocumentSelector"></a><span class="code-item" id=587>DocumentSelector</span>

<div class="comment"><p>A language selector is the combination of one or many language identifiers
and <a href="#DocumentFilter">language filters</a>.</p>
<p><em>Note</em> that a document selector that is just a language identifier selects <em>all</em>
documents, even those that are not saved on disk. Only use such selectors when
a feature works without further context, e.g. without the need to resolve related
&#39;files&#39;.</p>
<p><strong>Example</strong></p>
<pre class="shiki" data-lang="ts" shiki-themes dark-plus light-plus" style="--shiki-dark:#D4D4D4;--shiki-light:#000000;--shiki-dark-bg:#1E1E1E;--shiki-light-bg:#FFFFFF" tabindex="0"><code><span class="line"><span style="--shiki-dark:#569CD6;--shiki-light:#0000FF">let</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080"> sel</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">: </span><span style="--shiki-dark:#4EC9B0;--shiki-light:#267F99">DocumentSelector</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> = { </span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">scheme:</span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515"> 'file'</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">, </span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">language:</span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515"> 'typescript'</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> };</span></span>
<span class="line"></span></code></pre>
</div>
