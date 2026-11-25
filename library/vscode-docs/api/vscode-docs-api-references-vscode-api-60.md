---
title: "VS Code API: lm (cont. 4)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: lm (cont. 4)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-59.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-61.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: lm (cont. 4).

## lm (cont. 4)

<a name="lm.registerMcpServerDefinitionProvider"></a><span class="ts" id=5142 data-target="#details-5142" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">registerMcpServerDefinitionProvider</span><span>(</span><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">provider</span><span>: </span><a class="type-ref" href="#McpServerDefinitionProvider&amp;lt;T&amp;gt;">McpServerDefinitionProvider</a><span>)</span><span>: </span><a class="type-ref" href="#Disposable">Disposable</a></span>
<div class="details collapse" id="details-5142">
<div class="comment"><p>Registers a provider that publishes Model Context Protocol servers for the editor to
consume. This allows MCP servers to be dynamically provided to the editor in
addition to those the user creates in their configuration files.</p>
<p>Before calling this method, extensions must register the <code>contributes.mcpServerDefinitionProviders</code>
extension point with the corresponding <a href="#lm.registerMcpServerDefinitionProvider.id">id</a>, for example:</p>
<pre class="shiki" data-lang="js" shiki-themes dark-plus light-plus" style="--shiki-dark:#D4D4D4;--shiki-light:#000000;--shiki-dark-bg:#1E1E1E;--shiki-light-bg:#FFFFFF" tabindex="0"><code><span class="line"><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">    "contributes"</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">: {</span></span>
<span class="line"><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">        "mcpServerDefinitionProviders"</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">:</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> [</span></span>
<span class="line"><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">            {</span></span>

## lm (cont. 5)

<span class="line"><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">                "id"</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">:</span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515"> "cool-cloud-registry.mcp-servers"</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">,</span></span>
<span class="line"><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">                "label"</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">:</span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515"> "Cool Cloud Registry"</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">,</span></span>
<span class="line"><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">            }</span></span>
<span class="line"><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">        ]</span></span>
<span class="line"><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">    }</span></span></code></pre>
<p>When a new McpServerDefinitionProvider is available, the editor will, by default,
automatically invoke it to discover new servers and tools when a chat message is
submitted. To enable this flow, extensions should call
<code>registerMcpServerDefinitionProvider</code> during activation.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The ID of the provider, which is unique to the extension.</p>
</div></td></tr>
<tr><td><span class="ident">provider</span><span>: </span><a class="type-ref" href="#McpServerDefinitionProvider&amp;lt;T&amp;gt;">McpServerDefinitionProvider</a></td><td><div class="comment"><p>The provider to register</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>

## lm (cont. 6)

<tr><td><a class="type-ref" href="#Disposable">Disposable</a></td><td><div class="comment"><p>A disposable that unregisters the provider when disposed.</p>
</div></td></tr>
</table>
</div>
</div>
