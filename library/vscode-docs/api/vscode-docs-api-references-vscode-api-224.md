---
title: "VS Code API: <a name=\"DebugAdapterTracker\"></a><span class=\"code-item\" id=4149>DebugAdapterTracker</span> (cont. 3)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"DebugAdapterTracker\"></a><span class=\"code-item\" id=4149>DebugAdapterTracker</span> (cont. 3)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-223.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-225.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DebugAdapterTracker"></a><span class="code-item" id=4149>DebugAdapterTracker</span> (cont. 3).

## <a name="DebugAdapterTracker"></a><span class="code-item" id=4149>DebugAdapterTracker</span> (cont. 3)

<a name="DebugAdapterTracker.onExit"></a><span class="ts" id=4164 data-target="#details-4164" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onExit</span><span>(</span><span class="ident">code</span><span>: </span><span class="type-intrinsic">number</span>, <span class="ident">signal</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-4164">
<div class="comment"><p>The debug adapter has exited with the given exit code or signal.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">code</span><span>: </span><span class="type-intrinsic">number</span></td><td><div class="comment"></div></td></tr>
<tr><td><span class="ident">signal</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"></div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="DebugAdapterTrackerFactory"></a><span class="code-item" id=4167>DebugAdapterTrackerFactory</span>

<div class="comment"><p>A debug adapter factory that creates <a href="#DebugAdapterTracker">debug adapter trackers</a>.</p>
</div>

#### Methods

<a name="DebugAdapterTrackerFactory.createDebugAdapterTracker"></a><span class="ts" id=4169 data-target="#details-4169" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">createDebugAdapterTracker</span><span>(</span><span class="ident">session</span><span>: </span><a class="type-ref" href="#DebugSession">DebugSession</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#DebugAdapterTracker">DebugAdapterTracker</a>&gt;</span>
<div class="details collapse" id="details-4169">
<div class="comment"><p>The method &#39;createDebugAdapterTracker&#39; is called at the start of a debug session in order
to return a &quot;tracker&quot; object that provides read-access to the communication between the editor and a debug adapter.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">session</span><span>: </span><a class="type-ref" href="#DebugSession">DebugSession</a></td><td><div class="comment"><p>The <a href="#DebugSession">debug session</a> for which the debug adapter tracker will be used.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#DebugAdapterTracker">DebugAdapterTracker</a>&gt;</td><td><div class="comment"><p>A <a href="#DebugAdapterTracker">debug adapter tracker</a> or undefined.</p>
</div></td></tr>
</table>
</div>
</div>
