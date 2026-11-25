---
title: "VS Code API: <a name=\"McpServerDefinitionProvider\"></a><span class=\"code-item\" id=5070>McpServerDefinitionProvider&lt;T&"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"McpServerDefinitionProvider\"></a><span class=\"code-item\" id=5070>McpServerDefinitionProvider&lt;T&."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-404.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-406.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="McpServerDefinitionProvider"></a><span class="code-item" id=5070>McpServerDefinitionProvider&lt;T&.

## <a name="McpServerDefinitionProvider"></a><span class="code-item" id=5070>McpServerDefinitionProvider&lt;T&gt;</span> (cont. 1)

<a name="McpServerDefinitionProvider.provideMcpServerDefinitions"></a><span class="ts" id=5074 data-target="#details-5074" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">provideMcpServerDefinitions</span><span>(</span><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<span class="type-ref">T</span>[]&gt;</span>
<div class="details collapse" id="details-5074">
<div class="comment"><p>Provides available MCP servers. The editor will call this method eagerly
to ensure the availability of servers for the language model, and so
extensions should not take actions which would require user
interaction, such as authentication.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<span class="type-ref">T</span>[]&gt;</td><td><div class="comment"><p>An array of MCP available MCP servers</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="McpServerDefinitionProvider"></a><span class="code-item" id=5070>McpServerDefinitionProvider&lt;T&gt;</span> (cont. 2)

<a name="McpServerDefinitionProvider.resolveMcpServerDefinition"></a><span class="ts" id=5077 data-target="#details-5077" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">resolveMcpServerDefinition</span><span>(</span><span class="ident">server</span><span>: </span><span class="type-ref">T</span>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<span class="type-ref">T</span>&gt;</span>
<div class="details collapse" id="details-5077">
<div class="comment"><p>This function will be called when the editor needs to start a MCP server.
At this point, the extension may take any actions which may require user
interaction, such as authentication. Any non-<code>readonly</code> property of the
server may be modified, and the extension should return the resolved server.</p>
<p>The extension may return undefined to indicate that the server
should not be started, or throw an error. If there is a pending tool
call, the editor will cancel it and return an error message to the
language model.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">server</span><span>: </span><span class="type-ref">T</span></td><td><div class="comment"><p>The MCP server to resolve</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<span class="type-ref">T</span>&gt;</td><td><div class="comment"><p>The resolved server or thenable that resolves to such. This may

## <a name="McpServerDefinitionProvider"></a><span class="code-item" id=5070>McpServerDefinitionProvider&lt;T&gt;</span> (cont. 3)

be the given <code>server</code> definition with non-readonly properties filled in.</p>
</div></td></tr>
</table>
</div>
</div>
