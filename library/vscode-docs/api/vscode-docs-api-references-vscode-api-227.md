---
title: "VS Code API: <a name=\"DebugConfigurationProvider\"></a><span class=\"code-item\" id=4090>DebugConfigurationProvider</span> "
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"DebugConfigurationProvider\"></a><span class=\"code-item\" id=4090>DebugConfigurationProvider</span> ."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-226.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-228.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DebugConfigurationProvider"></a><span class="code-item" id=4090>DebugConfigurationProvider</span> .

## <a name="DebugConfigurationProvider"></a><span class="code-item" id=4090>DebugConfigurationProvider</span> (cont. 4)

<a name="DebugConfigurationProvider.resolveDebugConfigurationWithSubstitutedVariables"></a><span class="ts" id=4101 data-target="#details-4101" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">resolveDebugConfigurationWithSubstitutedVariables</span><span>(</span><span class="ident">folder</span><span>: </span><a class="type-ref" href="#WorkspaceFolder">WorkspaceFolder</a>, <span class="ident">debugConfiguration</span><span>: </span><a class="type-ref" href="#DebugConfiguration">DebugConfiguration</a>, <span class="ident">token</span><span>?</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#DebugConfiguration">DebugConfiguration</a>&gt;</span>
<div class="details collapse" id="details-4101">
<div class="comment"><p>This hook is directly called after &#39;resolveDebugConfiguration&#39; but with all variables substituted.
It can be used to resolve or verify a <a href="#DebugConfiguration">debug configuration</a> by filling in missing values or by adding/changing/removing attributes.
If more than one debug configuration provider is registered for the same type, the &#39;resolveDebugConfigurationWithSubstitutedVariables&#39; calls are chained
in arbitrary order and the initial debug configuration is piped through the chain.
Returning the value &#39;undefined&#39; prevents the debug session from starting.
Returning the value &#39;null&#39; prevents the debug session from starting and opens the underlying debug configuration instead.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>

## <a name="DebugConfigurationProvider"></a><span class="code-item" id=4090>DebugConfigurationProvider</span> (cont. 5)

<tr><td><span class="ident">folder</span><span>: </span><a class="type-ref" href="#WorkspaceFolder">WorkspaceFolder</a></td><td><div class="comment"><p>The workspace folder from which the configuration originates from or <code>undefined</code> for a folderless setup.</p>
</div></td></tr>
<tr><td><span class="ident">debugConfiguration</span><span>: </span><a class="type-ref" href="#DebugConfiguration">DebugConfiguration</a></td><td><div class="comment"><p>The <a href="#DebugConfiguration">debug configuration</a> to resolve.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>?</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#DebugConfiguration">DebugConfiguration</a>&gt;</td><td><div class="comment"><p>The resolved debug configuration or undefined or null.</p>
</div></td></tr>
</table>
</div>
</div>
