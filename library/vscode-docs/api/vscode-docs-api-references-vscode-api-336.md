---
title: "VS Code API: <a name=\"HoverProvider\"></a><span class=\"code-item\" id=733>HoverProvider</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"HoverProvider\"></a><span class=\"code-item\" id=733>HoverProvider</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-335.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-337.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="HoverProvider"></a><span class="code-item" id=733>HoverProvider</span> (cont. 1).

## <a name="HoverProvider"></a><span class="code-item" id=733>HoverProvider</span> (cont. 1)

<a name="HoverProvider.provideHover"></a><span class="ts" id=735 data-target="#details-735" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">provideHover</span><span>(</span><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a>, <span class="ident">position</span><span>: </span><a class="type-ref" href="#Position">Position</a>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#Hover">Hover</a>&gt;</span>
<div class="details collapse" id="details-735">
<div class="comment"><p>Provide a hover for the given position and document. Multiple hovers at the same
position will be merged by the editor. A hover can have a range which defaults
to the word range at the position when omitted.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a></td><td><div class="comment"><p>The document in which the command was invoked.</p>
</div></td></tr>
<tr><td><span class="ident">position</span><span>: </span><a class="type-ref" href="#Position">Position</a></td><td><div class="comment"><p>The position at which the command was invoked.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>

## <a name="HoverProvider"></a><span class="code-item" id=733>HoverProvider</span> (cont. 2)

<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#Hover">Hover</a>&gt;</td><td><div class="comment"><p>A hover or a thenable that resolves to such. The lack of a result can be
signaled by returning <code>undefined</code> or <code>null</code>.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="IconPath"></a><span class="code-item" id=252>IconPath</span>

<div class="comment"><p>Represents an icon in the UI. This is either an uri, separate uris for the light- and dark-themes,
or a <a href="#ThemeIcon">theme icon</a>.</p>
</div>

<a name="IconPath"></a><span class="ts" id=252 data-target="#details-252" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">IconPath</span><span>: </span><a class="type-ref" href="#Uri">Uri</a> &#124; {dark: <a class="type-ref" href="#Uri">Uri</a>, light: <a class="type-ref" href="#Uri">Uri</a>} &#124; <a class="type-ref" href="#ThemeIcon">ThemeIcon</a></span>
