---
title: "VS Code API: debug (cont. 10)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: debug (cont. 10)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-14.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-16.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: debug (cont. 10).

## debug (cont. 10)

More than one provider can be registered for the same type.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">debugType</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The debug type for which the provider is registered.</p>
</div></td></tr>
<tr><td><span class="ident">provider</span><span>: </span><a class="type-ref" href="#DebugConfigurationProvider">DebugConfigurationProvider</a></td><td><div class="comment"><p>The <a href="#DebugConfigurationProvider">debug configuration provider</a> to register.</p>
</div></td></tr>
<tr><td><span class="ident">triggerKind</span><span>?</span><span>: </span><a class="type-ref" href="#DebugConfigurationProviderTriggerKind">DebugConfigurationProviderTriggerKind</a></td><td><div class="comment"><p>The <a href="#DebugConfigurationProviderTriggerKind">trigger</a> for which the &#39;provideDebugConfiguration&#39; method of the provider is registered. If <code>triggerKind</code> is missing, the value <code>DebugConfigurationProviderTriggerKind.Initial</code> is assumed.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Disposable">Disposable</a></td><td><div class="comment"><p>A <a href="#Disposable">Disposable</a> that unregisters this provider when being disposed.</p>
</div></td></tr>
</table>
</div>
</div>

## debug (cont. 11)

<a name="debug.removeBreakpoints"></a><span class="ts" id=4281 data-target="#details-4281" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">removeBreakpoints</span><span>(</span><span class="ident">breakpoints</span><span>: </span>readonly <a class="type-ref" href="#Breakpoint">Breakpoint</a>[]<span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-4281">
<div class="comment"><p>Remove breakpoints.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">breakpoints</span><span>: </span>readonly <a class="type-ref" href="#Breakpoint">Breakpoint</a>[]</td><td><div class="comment"><p>The breakpoints to remove.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
