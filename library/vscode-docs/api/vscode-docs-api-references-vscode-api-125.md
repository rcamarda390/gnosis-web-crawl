---
title: "VS Code API: workspace (cont. 56)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: workspace (cont. 56)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-124.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-126.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: workspace (cont. 56).

## workspace (cont. 56)

<tr><td><span class="ident">provider</span><span>: </span><a class="type-ref" href="#WorkspaceTimelineProvider">WorkspaceTimelineProvider</a></td><td><div class="comment"><p>A workspace timeline provider.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Disposable">Disposable</a></td><td><div class="comment"><p>A <a href="#Disposable">Disposable</a> that unregisters this provider when being disposed.</p>
</div></td></tr>
</table>
</div>
</div>

<a name="workspace.save"></a><span class="ts" id=3415 data-target="#details-3415" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">save</span><span>(</span><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#Uri">Uri</a>&gt;</span>
<div class="details collapse" id="details-3415">
<div class="comment"><p>Saves the editor identified by the given resource and returns the resulting resource or <code>undefined</code>
if save was not successful or no editor with the given resource was found.</p>
<p><strong>Note</strong> that an editor with the provided resource must be opened in order to be saved.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>the associated uri for the opened editor to save.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#Uri">Uri</a>&gt;</td><td><div class="comment"><p>A thenable that resolves when the save operation has finished.</p>
</div></td></tr>
</table>
</div>
</div>

## workspace (cont. 57)

<a name="workspace.saveAll"></a><span class="ts" id=3421 data-target="#details-3421" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">saveAll</span><span>(</span><span class="ident">includeUntitled</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">boolean</span>&gt;</span>
<div class="details collapse" id="details-3421">
<div class="comment"><p>Save all dirty files.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">includeUntitled</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></td><td><div class="comment"><p>Also save files that have been created during this session.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">boolean</span>&gt;</td><td><div class="comment"><p>A thenable that resolves when the files have been saved. Will return <code>false</code>
for any file that failed to save.</p>
</div></td></tr>
</table>
</div>
</div>
