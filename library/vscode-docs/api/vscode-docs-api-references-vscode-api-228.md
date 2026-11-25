---
title: "VS Code API: <a name=\"DebugConfigurationProviderTriggerKind\"></a><span class=\"code-item\" id=4236>DebugConfigurationProvi"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"DebugConfigurationProviderTriggerKind\"></a><span class=\"code-item\" id=4236>DebugConfigurationProvi."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-227.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-229.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DebugConfigurationProviderTriggerKind"></a><span class="code-item" id=4236>DebugConfigurationProvi.

## <a name="DebugConfigurationProviderTriggerKind"></a><span class="code-item" id=4236>DebugConfigurationProviderTriggerKind</span>

<div class="comment"><p>A DebugConfigurationProviderTriggerKind specifies when the <code>provideDebugConfigurations</code> method of a <code>DebugConfigurationProvider</code> is triggered.
Currently there are two situations: to provide the initial debug configurations for a newly created launch.json or
to provide dynamically generated debug configurations when the user asks for them through the UI (e.g. via the &quot;Select and Start Debugging&quot; command).
A trigger kind is used when registering a <code>DebugConfigurationProvider</code> with <a href="#debug.registerDebugConfigurationProvider">debug.registerDebugConfigurationProvider</a>.</p>
</div>

#### Enumeration Members

<a name="DebugConfigurationProviderTriggerKind.Initial"></a><span class="ts" id=4237 data-target="#details-4237" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Initial</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-4237">
<div class="comment"><p><code>DebugConfigurationProvider.provideDebugConfigurations</code> is called to provide the initial debug configurations for a newly created launch.json.</p>
</div>
</div>

<a name="DebugConfigurationProviderTriggerKind.Dynamic"></a><span class="ts" id=4238 data-target="#details-4238" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Dynamic</span><span>: </span><span class="type-literal">2</span></span>
<div class="details collapse" id="details-4238">
<div class="comment"><p><code>DebugConfigurationProvider.provideDebugConfigurations</code> is called to provide dynamically generated debug configurations when the user asks for them through the UI (e.g. via the &quot;Select and Start Debugging&quot; command).</p>
</div>
</div>

## <a name="DebugConsole"></a><span class="code-item" id=4171>DebugConsole</span>

<div class="comment"><p>Represents the debug console.</p>
</div>

#### Methods

<a name="DebugConsole.append"></a><span class="ts" id=4173 data-target="#details-4173" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">append</span><span>(</span><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-4173">
<div class="comment"><p>Append the given value to the debug console.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>A string, falsy values will not be printed.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
