---
title: "VS Code API: workspace (cont. 52)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: workspace (cont. 52)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-122.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-124.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: workspace (cont. 52).

## workspace (cont. 52)

<a name="workspace.registerTextDocumentContentProvider"></a><span class="ts" id=3445 data-target="#details-3445" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">registerTextDocumentContentProvider</span><span>(</span><span class="ident">scheme</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">provider</span><span>: </span><a class="type-ref" href="#TextDocumentContentProvider">TextDocumentContentProvider</a><span>)</span><span>: </span><a class="type-ref" href="#Disposable">Disposable</a></span>
<div class="details collapse" id="details-3445">
<div class="comment"><p>Register a text document content provider.</p>
<p>Only one provider can be registered per scheme.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">scheme</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The uri-scheme to register for.</p>
</div></td></tr>
<tr><td><span class="ident">provider</span><span>: </span><a class="type-ref" href="#TextDocumentContentProvider">TextDocumentContentProvider</a></td><td><div class="comment"><p>A content provider.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Disposable">Disposable</a></td><td><div class="comment"><p>A <a href="#Disposable">Disposable</a> that unregisters this provider when being disposed.</p>
</div></td></tr>
</table>
</div>
</div>

## workspace (cont. 53)

<a name="workspace.registerTimelineProvider"></a><span class="ts" id=3476 data-target="#details-3476" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">registerTimelineProvider</span><span>(</span><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">scheme</span><span>: </span><span class="type-intrinsic">string</span> &#124; readonly <span class="type-intrinsic">string</span>[], <span class="ident">provider</span><span>: </span><a class="type-ref" href="#TimelineProvider">TimelineProvider</a><span>)</span><span>: </span><a class="type-ref" href="#Disposable">Disposable</a></span>
<div class="details collapse" id="details-3476">
<div class="comment"><p>Register a provider for the timelines of files and folders.</p>
<p>Multiple providers can be registered. In that case, providers are asked in parallel and the results
are merged. A failing provider (rejected promise or exception) will not cause a failure of the whole
operation.</p>
<p>To activate your extension when the Timeline view is shown, use the <code>onView:timeline</code> activation event.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>A unique identifier for this provider. It is passed to commands and used to filter the Timeline view.
Registering two timeline providers with the same id fails. A <a href="#WorkspaceTimelineProvider">WorkspaceTimelineProvider</a> registered by
the same extension can use the same id, in which case both are shown as one source of the Timeline view.</p>
</div></td></tr>
