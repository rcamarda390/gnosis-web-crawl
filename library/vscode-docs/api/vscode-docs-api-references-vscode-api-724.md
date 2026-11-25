---
title: "VS Code API: <a name=\"WorkspaceSymbolProvider\"></a><span class=\"code-item\" id=873>WorkspaceSymbolProvider&lt;T&gt;</span"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"WorkspaceSymbolProvider\"></a><span class=\"code-item\" id=873>WorkspaceSymbolProvider&lt;T&gt;</span."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-723.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-725.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="WorkspaceSymbolProvider"></a><span class="code-item" id=873>WorkspaceSymbolProvider&lt;T&gt;</span.

## <a name="WorkspaceSymbolProvider"></a><span class="code-item" id=873>WorkspaceSymbolProvider&lt;T&gt;</span> (cont. 2)

<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<span class="type-ref">T</span>[]&gt;</td><td><div class="comment"><p>An array of document highlights or a thenable that resolves to such. The lack of a result can be
signaled by returning <code>undefined</code>, <code>null</code>, or an empty array.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="WorkspaceSymbolProvider"></a><span class="code-item" id=873>WorkspaceSymbolProvider&lt;T&gt;</span> (cont. 3)

<a name="WorkspaceSymbolProvider.resolveWorkspaceSymbol"></a><span class="ts" id=880 data-target="#details-880" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">resolveWorkspaceSymbol</span><span>(</span><span class="ident">symbol</span><span>: </span><span class="type-ref">T</span>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<span class="type-ref">T</span>&gt;</span>
<div class="details collapse" id="details-880">
<div class="comment"><p>Given a symbol fill in its <a href="#SymbolInformation.location">location</a>. This method is called whenever a symbol
is selected in the UI. Providers can implement this method and return incomplete symbols from
<a href="#WorkspaceSymbolProvider.provideWorkspaceSymbols">provideWorkspaceSymbols</a> which often helps to improve
performance.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">symbol</span><span>: </span><span class="type-ref">T</span></td><td><div class="comment"><p>The symbol that is to be resolved. Guaranteed to be an instance of an object returned from an
earlier call to <code>provideWorkspaceSymbols</code>.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<span class="type-ref">T</span>&gt;</td><td><div class="comment"><p>The resolved symbol or a thenable that resolves to that. When no result is returned,
the given <code>symbol</code> is used.</p>
</div></td></tr>
</table>
</div>

## <a name="WorkspaceSymbolProvider"></a><span class="code-item" id=873>WorkspaceSymbolProvider&lt;T&gt;</span> (cont. 4)

</div>

## <a name="WorkspaceTimelineProvider"></a><span class="code-item" id=3380>WorkspaceTimelineProvider</span>

<div class="comment"><p>Provides the timeline of the whole workspace, for example the history of the workspace&#39;s repositories.
In a multi-root workspace, the timeline covers all workspace folders.</p>
<p>While the workspace timeline is shown, the <code>timelineForWorkspace</code> context key is <code>true</code>.</p>
</div>

#### Events

<a name="WorkspaceTimelineProvider.onDidChangeWorkspaceTimeline"></a><span class="ts" id=3381 data-target="#details-3381" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeWorkspaceTimeline</span><span>?</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-3381">
<div class="comment"><p>An optional event to signal that the workspace timeline from this provider has changed.</p>
<p>Items that are already shown are requested again, so changed and removed items are updated.</p>
</div>
</div>

#### Methods
