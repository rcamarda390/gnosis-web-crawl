---
title: "VS Code API: <a name=\"TerminalLinkProvider\"></a><span class=\"code-item\" id=2000>TerminalLinkProvider&lt;T&gt;</span> (co"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TerminalLinkProvider\"></a><span class=\"code-item\" id=2000>TerminalLinkProvider&lt;T&gt;</span> (co."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-576.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-578.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TerminalLinkProvider"></a><span class="code-item" id=2000>TerminalLinkProvider&lt;T&gt;</span> (co.

## <a name="TerminalLinkProvider"></a><span class="code-item" id=2000>TerminalLinkProvider&lt;T&gt;</span> (cont. 1)

<a name="TerminalLinkProvider.provideTerminalLinks"></a><span class="ts" id=2003 data-target="#details-2003" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">provideTerminalLinks</span><span>(</span><span class="ident">context</span><span>: </span><a class="type-ref" href="#TerminalLinkContext">TerminalLinkContext</a>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<span class="type-ref">T</span>[]&gt;</span>
<div class="details collapse" id="details-2003">
<div class="comment"><p>Provide terminal links for the given context. Note that this can be called multiple times
even before previous calls resolve, make sure to not share global objects (eg. <code>RegExp</code>)
that could have problems when asynchronous usage may overlap.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">context</span><span>: </span><a class="type-ref" href="#TerminalLinkContext">TerminalLinkContext</a></td><td><div class="comment"><p>Information about what links are being provided for.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<span class="type-ref">T</span>[]&gt;</td><td><div class="comment"><p>A list of terminal links for the given line.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="TerminalLocation"></a><span class="code-item" id=1953>TerminalLocation</span>

<div class="comment"><p>The location of the terminal.</p>
</div>

#### Enumeration Members

<a name="TerminalLocation.Panel"></a><span class="ts" id=1954 data-target="#details-1954" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Panel</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-1954">
<div class="comment"><p>In the terminal view</p>
</div>
</div>

<a name="TerminalLocation.Editor"></a><span class="ts" id=1955 data-target="#details-1955" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Editor</span><span>: </span><span class="type-literal">2</span></span>
<div class="details collapse" id="details-1955">
<div class="comment"><p>In the editor area</p>
</div>
</div>
