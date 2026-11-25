---
title: "VS Code API: <a name=\"DocumentSemanticTokensProvider\"></a><span class=\"code-item\" id=1136>DocumentSemanticTokensProvider"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"DocumentSemanticTokensProvider\"></a><span class=\"code-item\" id=1136>DocumentSemanticTokensProvider."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-277.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-279.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DocumentSemanticTokensProvider"></a><span class="code-item" id=1136>DocumentSemanticTokensProvider.

## <a name="DocumentSemanticTokensProvider"></a><span class="code-item" id=1136>DocumentSemanticTokensProvider</span> (cont. 6)

<pre class="shiki" data-lang="text" shiki-themes dark-plus light-plus" style="--shiki-dark:#D4D4D4;--shiki-light:#000000;--shiki-dark-bg:#1E1E1E;--shiki-light-bg:#FFFFFF" tabindex="0"><code><span class="line"><span>   // 1st token,  2nd token,  3rd token</span></span>
<span class="line"><span>   [  3,5,3,0,3,  0,5,4,1,0,  3,2,7,2,0 ]</span></span></code></pre>
<p>It is possible to express these new tokens in terms of an edit applied to the previous tokens:</p>
<pre class="shiki" data-lang="text" shiki-themes dark-plus light-plus" style="--shiki-dark:#D4D4D4;--shiki-light:#000000;--shiki-dark-bg:#1E1E1E;--shiki-light-bg:#FFFFFF" tabindex="0"><code><span class="line"><span>   [  2,5,3,0,3,  0,5,4,1,0,  3,2,7,2,0 ] // old tokens</span></span>
<span class="line"><span>   [  3,5,3,0,3,  0,5,4,1,0,  3,2,7,2,0 ] // new tokens</span></span>
<span class="line"><span></span></span>
<span class="line"><span>   edit: { start:  0, deleteCount: 1, data: [3] } // replace integer at offset 0 with 3</span></span></code></pre>
<p><em>NOTE</em>: If the provider cannot compute <code>SemanticTokensEdits</code>, it can &quot;give up&quot; and return all the tokens in the document again.
<em>NOTE</em>: All edits in <code>SemanticTokensEdits</code> contain indices in the old integers array, so they all refer to the previous result state.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a></td><td><div class="comment"></div></td></tr>
<tr><td><span class="ident">previousResultId</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"></div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"></div></td></tr>

## <a name="DocumentSemanticTokensProvider"></a><span class="code-item" id=1136>DocumentSemanticTokensProvider</span> (cont. 7)

<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#SemanticTokens">SemanticTokens</a> &#124; <a class="type-ref" href="#SemanticTokensEdits">SemanticTokensEdits</a>&gt;</td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="DocumentSymbol"></a><span class="code-item" id=851>DocumentSymbol</span>

<div class="comment"><p>Represents programming constructs like variables, classes, interfaces etc. that appear in a document. Document
symbols can be hierarchical and they have two ranges: one that encloses its definition and one that points to
its most interesting range, e.g. the range of an identifier.</p>
</div>

#### Constructors
