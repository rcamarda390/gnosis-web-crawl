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
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-276.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-278.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DocumentSemanticTokensProvider"></a><span class="code-item" id=1136>DocumentSemanticTokensProvider.

## <a name="DocumentSemanticTokensProvider"></a><span class="code-item" id=1136>DocumentSemanticTokensProvider</span> (cont. 4)

<pre class="shiki" data-lang="text" shiki-themes dark-plus light-plus" style="--shiki-dark:#D4D4D4;--shiki-light:#000000;--shiki-dark-bg:#1E1E1E;--shiki-light-bg:#FFFFFF" tabindex="0"><code><span class="line"><span>   // 1st token,  2nd token,  3rd token</span></span>
<span class="line"><span>   [  2,5,3,0,3,  0,5,4,1,0,  3,2,7,2,0 ]</span></span></code></pre>
<p><em>See also</em>
<a href="#SemanticTokensBuilder">SemanticTokensBuilder</a> for a helper to encode tokens as integers.
<em>NOTE</em>: When doing edits, it is possible that multiple edits occur until the editor decides to invoke the semantic tokens provider.
<em>NOTE</em>: If the provider cannot temporarily compute semantic tokens, it can indicate this by throwing an error with the message &#39;Busy&#39;.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a></td><td><div class="comment"></div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"></div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#SemanticTokens">SemanticTokens</a>&gt;</td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="DocumentSemanticTokensProvider"></a><span class="code-item" id=1136>DocumentSemanticTokensProvider</span> (cont. 5)

<a name="DocumentSemanticTokensProvider.provideDocumentSemanticTokensEdits"></a><span class="ts" id=1143 data-target="#details-1143" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">provideDocumentSemanticTokensEdits</span><span>(</span><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a>, <span class="ident">previousResultId</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#SemanticTokens">SemanticTokens</a> &#124; <a class="type-ref" href="#SemanticTokensEdits">SemanticTokensEdits</a>&gt;</span>
<div class="details collapse" id="details-1143">
<div class="comment"><p>Instead of always returning all the tokens in a file, it is possible for a <code>DocumentSemanticTokensProvider</code> to implement
this method (<code>provideDocumentSemanticTokensEdits</code>) and then return incremental updates to the previously provided semantic tokens.</p>
<hr>
<h3 id="how-tokens-change-when-the-document-changes">How tokens change when the document changes</h3>
<p>Suppose that <code>provideDocumentSemanticTokens</code> has previously returned the following semantic tokens:</p>
<pre class="shiki" data-lang="text" shiki-themes dark-plus light-plus" style="--shiki-dark:#D4D4D4;--shiki-light:#000000;--shiki-dark-bg:#1E1E1E;--shiki-light-bg:#FFFFFF" tabindex="0"><code><span class="line"><span>   // 1st token,  2nd token,  3rd token</span></span>
<span class="line"><span>   [  2,5,3,0,3,  0,5,4,1,0,  3,2,7,2,0 ]</span></span></code></pre>
<p>Also suppose that after some edits, the new semantic tokens in a file are:</p>
