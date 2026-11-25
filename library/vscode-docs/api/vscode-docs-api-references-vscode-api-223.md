---
title: "VS Code API: <a name=\"DebugAdapterTracker\"></a><span class=\"code-item\" id=4149>DebugAdapterTracker</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"DebugAdapterTracker\"></a><span class=\"code-item\" id=4149>DebugAdapterTracker</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-222.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-224.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DebugAdapterTracker"></a><span class="code-item" id=4149>DebugAdapterTracker</span> (cont. 1).

## <a name="DebugAdapterTracker"></a><span class="code-item" id=4149>DebugAdapterTracker</span> (cont. 1)

<a name="DebugAdapterTracker.onWillReceiveMessage"></a><span class="ts" id=4153 data-target="#details-4153" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onWillReceiveMessage</span><span>(</span><span class="ident">message</span><span>: </span><span class="type-intrinsic">any</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-4153">
<div class="comment"><p>The debug adapter is about to receive a Debug Adapter Protocol message from the editor.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">message</span><span>: </span><span class="type-intrinsic">any</span></td><td><div class="comment"></div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

<a name="DebugAdapterTracker.onWillStartSession"></a><span class="ts" id=4151 data-target="#details-4151" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onWillStartSession</span><span>(</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-4151">
<div class="comment"><p>A session with the debug adapter is about to be started.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="DebugAdapterTracker"></a><span class="code-item" id=4149>DebugAdapterTracker</span> (cont. 2)

<a name="DebugAdapterTracker.onWillStopSession"></a><span class="ts" id=4159 data-target="#details-4159" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onWillStopSession</span><span>(</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-4159">
<div class="comment"><p>The debug adapter session is about to be stopped.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Methods

<a name="DebugAdapterTracker.onError"></a><span class="ts" id=4161 data-target="#details-4161" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onError</span><span>(</span><span class="ident">error</span><span>: </span><span class="type-ref-ts">Error</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-4161">
<div class="comment"><p>An error with the debug adapter has occurred.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">error</span><span>: </span><span class="type-ref-ts">Error</span></td><td><div class="comment"></div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
