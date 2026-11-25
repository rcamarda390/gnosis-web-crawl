---
title: "VS Code API: <a name=\"InlayHintsProvider\"></a><span class=\"code-item\" id=1423>InlayHintsProvider&lt;T&gt;</span> (cont. "
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"InlayHintsProvider\"></a><span class=\"code-item\" id=1423>InlayHintsProvider&lt;T&gt;</span> (cont. ."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-342.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-344.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="InlayHintsProvider"></a><span class="code-item" id=1423>InlayHintsProvider&lt;T&gt;</span> (cont. .

## <a name="InlayHintsProvider"></a><span class="code-item" id=1423>InlayHintsProvider&lt;T&gt;</span> (cont. 1)

<a name="InlayHintsProvider.provideInlayHints"></a><span class="ts" id=1427 data-target="#details-1427" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">provideInlayHints</span><span>(</span><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a>, <span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<span class="type-ref">T</span>[]&gt;</span>
<div class="details collapse" id="details-1427">
<div class="comment"><p>Provide inlay hints for the given range and document.</p>
<p><em>Note</em> that inlay hints that are not <a href="#Range.contains">contained</a> by the given range are ignored.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a></td><td><div class="comment"><p>The document in which the command was invoked.</p>
</div></td></tr>
<tr><td><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a></td><td><div class="comment"><p>The range for which inlay hints should be computed.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<span class="type-ref">T</span>[]&gt;</td><td><div class="comment"><p>An array of inlay hints or a thenable that resolves to such.</p>
</div></td></tr>

## <a name="InlayHintsProvider"></a><span class="code-item" id=1423>InlayHintsProvider&lt;T&gt;</span> (cont. 2)

</table>
</div>
</div>

<a name="InlayHintsProvider.resolveInlayHint"></a><span class="ts" id=1432 data-target="#details-1432" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">resolveInlayHint</span><span>(</span><span class="ident">hint</span><span>: </span><span class="type-ref">T</span>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<span class="type-ref">T</span>&gt;</span>
<div class="details collapse" id="details-1432">
<div class="comment"><p>Given an inlay hint fill in <a href="#InlayHint.tooltip">tooltip</a>, <a href="#InlayHint.textEdits">text edits</a>,
or complete label <a href="#InlayHintLabelPart">parts</a>.</p>
<p><em>Note</em> that the editor will resolve an inlay hint at most once.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">hint</span><span>: </span><span class="type-ref">T</span></td><td><div class="comment"><p>An inlay hint.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<span class="type-ref">T</span>&gt;</td><td><div class="comment"><p>The resolved inlay hint or a thenable that resolves to such. It is OK to return the given <code>item</code>. When no result is returned, the given <code>item</code> will be used.</p>
</div></td></tr>
</table>
</div>
</div>
