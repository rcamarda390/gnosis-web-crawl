---
title: "VS Code API: <a name=\"FileWillDeleteEvent\"></a><span class=\"code-item\" id=3312>FileWillDeleteEvent</span> (cont. 3)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"FileWillDeleteEvent\"></a><span class=\"code-item\" id=3312>FileWillDeleteEvent</span> (cont. 3)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-323.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-325.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="FileWillDeleteEvent"></a><span class="code-item" id=3312>FileWillDeleteEvent</span> (cont. 3).

## <a name="FileWillDeleteEvent"></a><span class="code-item" id=3312>FileWillDeleteEvent</span> (cont. 3)

<a name="FileWillDeleteEvent.waitUntil"></a><span class="ts" id=3318 data-target="#details-3318" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">waitUntil</span><span>(</span><span class="ident">thenable</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">any</span>&gt;<span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-3318">
<div class="comment"><p>Allows to pause the event until the provided thenable resolves.</p>
<p><em>Note:</em> This function can only be called during event dispatch.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">thenable</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">any</span>&gt;</td><td><div class="comment"><p>A thenable that delays saving.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="FileWillRenameEvent"></a><span class="code-item" id=3322>FileWillRenameEvent</span>

<div class="comment"><p>An event that is fired when files are going to be renamed.</p>
<p>To make modifications to the workspace before the files are renamed,
call the <a href="#FileWillCreateEvent.waitUntil"><code>waitUntil</code></a>-function with a
thenable that resolves to a <a href="#WorkspaceEdit">workspace edit</a>.</p>
</div>

#### Properties

<a name="FileWillRenameEvent.files"></a><span class="ts" id=3324 data-target="#details-3324" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">files</span><span>: </span>ReadonlyArray&lt;{newUri: <a class="type-ref" href="#Uri">Uri</a>, oldUri: <a class="type-ref" href="#Uri">Uri</a>}&gt;</span>
<div class="details collapse" id="details-3324">
<div class="comment"><p>The files that are going to be renamed.</p>
</div>
</div>

<a name="FileWillRenameEvent.token"></a><span class="ts" id=3323 data-target="#details-3323" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></span>
<div class="details collapse" id="details-3323">
<div class="comment"><p>A cancellation token.</p>
</div>
</div>

#### Methods
