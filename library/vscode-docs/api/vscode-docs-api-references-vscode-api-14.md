---
title: "VS Code API: debug (cont. 8)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: debug (cont. 8)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-13.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-15.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: debug (cont. 8).

## debug (cont. 8)

<a name="debug.registerDebugAdapterTrackerFactory"></a><span class="ts" id=4266 data-target="#details-4266" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">registerDebugAdapterTrackerFactory</span><span>(</span><span class="ident">debugType</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">factory</span><span>: </span><a class="type-ref" href="#DebugAdapterTrackerFactory">DebugAdapterTrackerFactory</a><span>)</span><span>: </span><a class="type-ref" href="#Disposable">Disposable</a></span>
<div class="details collapse" id="details-4266">
<div class="comment"><p>Register a debug adapter tracker factory for the given debug type.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">debugType</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The debug type for which the factory is registered or &#39;*&#39; for matching all debug types.</p>
</div></td></tr>
<tr><td><span class="ident">factory</span><span>: </span><a class="type-ref" href="#DebugAdapterTrackerFactory">DebugAdapterTrackerFactory</a></td><td><div class="comment"><p>The <a href="#DebugAdapterTrackerFactory">debug adapter tracker factory</a> to register.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Disposable">Disposable</a></td><td><div class="comment"><p>A <a href="#Disposable">Disposable</a> that unregisters this factory when being disposed.</p>
</div></td></tr>
</table>
</div>
</div>

## debug (cont. 9)

<a name="debug.registerDebugConfigurationProvider"></a><span class="ts" id=4257 data-target="#details-4257" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">registerDebugConfigurationProvider</span><span>(</span><span class="ident">debugType</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">provider</span><span>: </span><a class="type-ref" href="#DebugConfigurationProvider">DebugConfigurationProvider</a>, <span class="ident">triggerKind</span><span>?</span><span>: </span><a class="type-ref" href="#DebugConfigurationProviderTriggerKind">DebugConfigurationProviderTriggerKind</a><span>)</span><span>: </span><a class="type-ref" href="#Disposable">Disposable</a></span>
<div class="details collapse" id="details-4257">
<div class="comment"><p>Register a <a href="#DebugConfigurationProvider">debug configuration provider</a> for a specific debug type.
The optional <a href="#DebugConfigurationProviderTriggerKind">triggerKind</a> can be used to specify when the <code>provideDebugConfigurations</code> method of the provider is triggered.
Currently two trigger kinds are possible: with the value <code>Initial</code> (or if no trigger kind argument is given) the <code>provideDebugConfigurations</code> method is used to provide the initial debug configurations to be copied into a newly created launch.json.
With the trigger kind <code>Dynamic</code> the <code>provideDebugConfigurations</code> method is used to dynamically determine debug configurations to be presented to the user (in addition to the static configurations from the launch.json).
Please note that the <code>triggerKind</code> argument only applies to the <code>provideDebugConfigurations</code> method: so the <code>resolveDebugConfiguration</code> methods are not affected at all.
Registering a single provider with resolve methods for different trigger kinds, results in the same resolve methods called multiple times.
