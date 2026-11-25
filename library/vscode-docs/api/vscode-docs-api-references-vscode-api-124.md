---
title: "VS Code API: workspace (cont. 54)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: workspace (cont. 54)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-123.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-125.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: workspace (cont. 54).

## workspace (cont. 54)

<tr><td><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>A human-readable name for this provider, shown when filtering the Timeline view.</p>
</div></td></tr>
<tr><td><span class="ident">scheme</span><span>: </span><span class="type-intrinsic">string</span> &#124; readonly <span class="type-intrinsic">string</span>[]</td><td><div class="comment"><p>A scheme or schemes of the resources this provider provides timelines for. Use <code>*</code> to
target all resources.</p>
</div></td></tr>
<tr><td><span class="ident">provider</span><span>: </span><a class="type-ref" href="#TimelineProvider">TimelineProvider</a></td><td><div class="comment"><p>A timeline provider.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Disposable">Disposable</a></td><td><div class="comment"><p>A <a href="#Disposable">Disposable</a> that unregisters this provider when being disposed.</p>
</div></td></tr>
</table>
</div>
</div>

## workspace (cont. 55)

<a name="workspace.registerWorkspaceTimelineProvider"></a><span class="ts" id=3482 data-target="#details-3482" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">registerWorkspaceTimelineProvider</span><span>(</span><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">provider</span><span>: </span><a class="type-ref" href="#WorkspaceTimelineProvider">WorkspaceTimelineProvider</a><span>)</span><span>: </span><a class="type-ref" href="#Disposable">Disposable</a></span>
<div class="details collapse" id="details-3482">
<div class="comment"><p>Register a provider for the workspace timeline.</p>
<p>Multiple providers can be registered. In that case, providers are asked in parallel and the results
are merged. A failing provider (rejected promise or exception) will not cause a failure of the whole
operation.</p>
<p>To activate your extension when the Timeline view is shown, use the <code>onView:timeline</code> activation event.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>A unique identifier for this provider. It is passed to commands and used to filter the Timeline view.
Registering two workspace timeline providers with the same id fails. A <a href="#TimelineProvider">TimelineProvider</a> registered by
the same extension can use the same id, in which case both are shown as one source of the Timeline view.</p>
</div></td></tr>
<tr><td><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>A human-readable name for this provider, shown when filtering the Timeline view.</p>
</div></td></tr>
