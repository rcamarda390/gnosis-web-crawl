---
title: "VS Code API: <a name=\"DebugConfiguration\"></a><span class=\"code-item\" id=4066>DebugConfiguration</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"DebugConfiguration\"></a><span class=\"code-item\" id=4066>DebugConfiguration</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-224.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-226.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DebugConfiguration"></a><span class="code-item" id=4066>DebugConfiguration</span>.

## <a name="DebugConfiguration"></a><span class="code-item" id=4066>DebugConfiguration</span>

<div class="comment"><p>Configuration for a debug session.</p>
</div>

#### Properties

<a name="DebugConfiguration.name"></a><span class="ts" id=4068 data-target="#details-4068" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4068">
<div class="comment"><p>The name of the debug session.</p>
</div>
</div>

<a name="DebugConfiguration.request"></a><span class="ts" id=4069 data-target="#details-4069" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">request</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4069">
<div class="comment"><p>The request type of the debug session.</p>
</div>
</div>

<a name="DebugConfiguration.type"></a><span class="ts" id=4067 data-target="#details-4067" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">type</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4067">
<div class="comment"><p>The type of the debug session.</p>
</div>
</div>

## <a name="DebugConfigurationProvider"></a><span class="code-item" id=4090>DebugConfigurationProvider</span>

<div class="comment"><p>A debug configuration provider allows to add debug configurations to the debug service
and to resolve launch configurations before they are used to start a debug session.
A debug configuration provider is registered via <a href="#debug.registerDebugConfigurationProvider">debug.registerDebugConfigurationProvider</a>.</p>
</div>

#### Methods

## <a name="DebugConfigurationProvider"></a><span class="code-item" id=4090>DebugConfigurationProvider</span> (cont. 1)

<a name="DebugConfigurationProvider.provideDebugConfigurations"></a><span class="ts" id=4092 data-target="#details-4092" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">provideDebugConfigurations</span><span>(</span><span class="ident">folder</span><span>: </span><a class="type-ref" href="#WorkspaceFolder">WorkspaceFolder</a>, <span class="ident">token</span><span>?</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#DebugConfiguration">DebugConfiguration</a>[]&gt;</span>
<div class="details collapse" id="details-4092">
<div class="comment"><p>Provides <a href="#DebugConfiguration">debug configuration</a> to the debug service. If more than one debug configuration provider is
registered for the same type, debug configurations are concatenated in arbitrary order.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">folder</span><span>: </span><a class="type-ref" href="#WorkspaceFolder">WorkspaceFolder</a></td><td><div class="comment"><p>The workspace folder for which the configurations are used or <code>undefined</code> for a folderless setup.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>?</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#DebugConfiguration">DebugConfiguration</a>[]&gt;</td><td><div class="comment"><p>An array of <a href="#DebugConfiguration">debug configurations</a>.</p>
</div></td></tr>
</table>
</div>
</div>
