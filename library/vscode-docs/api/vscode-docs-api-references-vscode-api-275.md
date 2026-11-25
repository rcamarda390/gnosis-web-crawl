---
title: "VS Code API: <a name=\"DocumentSelector\"></a><span class=\"code-item\" id=587>DocumentSelector</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"DocumentSelector\"></a><span class=\"code-item\" id=587>DocumentSelector</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-274.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-276.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DocumentSelector"></a><span class="code-item" id=587>DocumentSelector</span> (cont. 1).

## <a name="DocumentSelector"></a><span class="code-item" id=587>DocumentSelector</span> (cont. 1)

<a name="DocumentSelector"></a><span class="ts" id=587 data-target="#details-587" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">DocumentSelector</span><span>: </span><a class="type-ref" href="#DocumentFilter">DocumentFilter</a> &#124; <span class="type-intrinsic">string</span> &#124; <span class="type-ref-ts">ReadonlyArray</span>&lt;<a class="type-ref" href="#DocumentFilter">DocumentFilter</a> &#124; <span class="type-intrinsic">string</span>&gt;</span>

## <a name="DocumentSemanticTokensProvider"></a><span class="code-item" id=1136>DocumentSemanticTokensProvider</span>

<div class="comment"><p>The document semantic tokens provider interface defines the contract between extensions and
semantic tokens.</p>
</div>

#### Events

<a name="DocumentSemanticTokensProvider.onDidChangeSemanticTokens"></a><span class="ts" id=1137 data-target="#details-1137" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeSemanticTokens</span><span>?</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-1137">
<div class="comment"><p>An optional event to signal that the semantic tokens from this provider have changed.</p>
</div>
</div>

#### Methods

## <a name="DocumentSemanticTokensProvider"></a><span class="code-item" id=1136>DocumentSemanticTokensProvider</span> (cont. 1)

<a name="DocumentSemanticTokensProvider.provideDocumentSemanticTokens"></a><span class="ts" id=1139 data-target="#details-1139" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">provideDocumentSemanticTokens</span><span>(</span><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#SemanticTokens">SemanticTokens</a>&gt;</span>
<div class="details collapse" id="details-1139">
<div class="comment"><p>Tokens in a file are represented as an array of integers. The position of each token is expressed relative to
the token before it, because most tokens remain stable relative to each other when edits are made in a file.</p>
<hr>
<p>In short, each token takes 5 integers to represent, so a specific token <code>i</code> in the file consists of the following array indices:</p>
<ul>
<li>at index <code>5*i</code>   - <code>deltaLine</code>: token line number, relative to the previous token</li>
<li>at index <code>5*i+1</code> - <code>deltaStart</code>: token start character, relative to the previous token (relative to 0 or the previous token&#39;s start if they are on the same line)</li>
<li>at index <code>5*i+2</code> - <code>length</code>: the length of the token. A token cannot be multiline.</li>
<li>at index <code>5*i+3</code> - <code>tokenType</code>: will be looked up in <code>SemanticTokensLegend.tokenTypes</code>. We currently ask that <code>tokenType</code> &lt; 65536.</li>
<li>at index <code>5*i+4</code> - <code>tokenModifiers</code>: each set bit will be looked up in <code>SemanticTokensLegend.tokenModifiers</code></li>
</ul>
<hr>
<h3 id="how-to-encode-tokens">How to encode tokens</h3>
