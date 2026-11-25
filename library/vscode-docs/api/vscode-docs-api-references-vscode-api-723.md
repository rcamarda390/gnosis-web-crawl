---
title: "VS Code API: <a name=\"WorkspaceFoldersChangeEvent\"></a><span class=\"code-item\" id=3338>WorkspaceFoldersChangeEvent</span"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"WorkspaceFoldersChangeEvent\"></a><span class=\"code-item\" id=3338>WorkspaceFoldersChangeEvent</span."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-722.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-724.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="WorkspaceFoldersChangeEvent"></a><span class="code-item" id=3338>WorkspaceFoldersChangeEvent</span.

## <a name="WorkspaceFoldersChangeEvent"></a><span class="code-item" id=3338>WorkspaceFoldersChangeEvent</span>

<div class="comment"><p>An event describing a change to the set of <a href="#workspace.workspaceFolders">workspace folders</a>.</p>
</div>

#### Properties

<a name="WorkspaceFoldersChangeEvent.added"></a><span class="ts" id=3339 data-target="#details-3339" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">added</span><span>: </span>readonly <a class="type-ref" href="#WorkspaceFolder">WorkspaceFolder</a>[]</span>
<div class="details collapse" id="details-3339">
<div class="comment"><p>Added workspace folders.</p>
</div>
</div>

<a name="WorkspaceFoldersChangeEvent.removed"></a><span class="ts" id=3340 data-target="#details-3340" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">removed</span><span>: </span>readonly <a class="type-ref" href="#WorkspaceFolder">WorkspaceFolder</a>[]</span>
<div class="details collapse" id="details-3340">
<div class="comment"><p>Removed workspace folders.</p>
</div>
</div>

## <a name="WorkspaceSymbolProvider"></a><span class="code-item" id=873>WorkspaceSymbolProvider&lt;T&gt;</span>

<div class="comment"><p>The workspace symbol provider interface defines the contract between extensions and
the <a href="https://code.visualstudio.com/docs/editor/editingevolved#_open-symbol-by-name">symbol search</a>-feature.</p>
</div>

#### Methods

## <a name="WorkspaceSymbolProvider"></a><span class="code-item" id=873>WorkspaceSymbolProvider&lt;T&gt;</span> (cont. 1)

<a name="WorkspaceSymbolProvider.provideWorkspaceSymbols"></a><span class="ts" id=876 data-target="#details-876" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">provideWorkspaceSymbols</span><span>(</span><span class="ident">query</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<span class="type-ref">T</span>[]&gt;</span>
<div class="details collapse" id="details-876">
<div class="comment"><p>Project-wide search for a symbol matching the given query string.</p>
<p>The <code>query</code>-parameter should be interpreted in a <em>relaxed way</em> as the editor will apply its own highlighting
and scoring on the results. A good rule of thumb is to match case-insensitive and to simply check that the
characters of <em>query</em> appear in their order in a candidate symbol. Don&#39;t use prefix, substring, or similar
strict matching.</p>
<p>To improve performance implementors can implement <code>resolveWorkspaceSymbol</code> and then provide symbols with partial
<a href="#SymbolInformation.location">location</a>-objects, without a <code>range</code> defined. The editor will then call
<code>resolveWorkspaceSymbol</code> for selected symbols only, e.g. when opening a workspace symbol.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">query</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>A query string, can be the empty string in which case all symbols should be returned.</p>
</div></td></tr>
