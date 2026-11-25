---
title: "VS Code API: <a name=\"Pseudoterminal\"></a><span class=\"code-item\" id=3065>Pseudoterminal</span> (cont. 23)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"Pseudoterminal\"></a><span class=\"code-item\" id=3065>Pseudoterminal</span> (cont. 23)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-477.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-479.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="Pseudoterminal"></a><span class="code-item" id=3065>Pseudoterminal</span> (cont. 23).

## <a name="Pseudoterminal"></a><span class="code-item" id=3065>Pseudoterminal</span> (cont. 23)

<a name="Pseudoterminal.setDimensions"></a><span class="ts" id=3079 data-target="#details-3079" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">setDimensions</span><span>(</span><span class="ident">dimensions</span><span>: </span><a class="type-ref" href="#TerminalDimensions">TerminalDimensions</a><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-3079">
<div class="comment"><p>Implement to handle when the number of rows and columns that fit into the terminal panel
changes, for example when font size changes or when the panel is resized. The initial
state of a terminal&#39;s dimensions should be treated as <code>undefined</code> until this is triggered
as the size of a terminal isn&#39;t known until it shows up in the user interface.</p>
<p>When dimensions are overridden by
<a href="#Pseudoterminal.onDidOverrideDimensions">onDidOverrideDimensions</a>, <code>setDimensions</code> will
continue to be called with the regular panel dimensions, allowing the extension continue
to react dimension changes.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">dimensions</span><span>: </span><a class="type-ref" href="#TerminalDimensions">TerminalDimensions</a></td><td><div class="comment"><p>The new dimensions.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="QuickDiffProvider"></a><span class="code-item" id=4013>QuickDiffProvider</span>

<div class="comment"><p>A quick diff provider provides a <a href="#Uri">uri</a> to the original state of a
modified resource. The editor will use this information to render ad&#39;hoc diffs
within the text.</p>
</div>

#### Methods

<a name="QuickDiffProvider.provideOriginalResource"></a><span class="ts" id=4015 data-target="#details-4015" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">provideOriginalResource</span><span>(</span><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#Uri">Uri</a>&gt;</span>
<div class="details collapse" id="details-4015">
<div class="comment"><p>Provide a <a href="#Uri">Uri</a> to the original resource of any given resource uri.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>The uri of the resource open in a text editor.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#Uri">Uri</a>&gt;</td><td><div class="comment"><p>A thenable that resolves to uri of the matching original resource.</p>
</div></td></tr>
</table>
</div>
</div>
