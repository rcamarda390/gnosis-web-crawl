---
title: "VS Code API: <a name=\"TabInputTerminal\"></a><span class=\"code-item\" id=4755>TabInputTerminal</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TabInputTerminal\"></a><span class=\"code-item\" id=4755>TabInputTerminal</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-551.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-553.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TabInputTerminal"></a><span class="code-item" id=4755>TabInputTerminal</span>.

## <a name="TabInputTerminal"></a><span class="code-item" id=4755>TabInputTerminal</span>

<div class="comment"><p>The tab represents a terminal in the editor area.</p>
</div>

#### Constructors

<a name="TabInputTerminal.TabInputTerminal"></a><span class="ts" id=4757 data-target="#details-4757" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">TabInputTerminal</span><span>(</span><span>)</span><span>: </span><a class="type-ref" href="#TabInputTerminal">TabInputTerminal</a></span>
<div class="details collapse" id="details-4757">
<div class="comment"><p>Constructs a terminal tab input.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#TabInputTerminal">TabInputTerminal</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="TabInputText"></a><span class="code-item" id=4715>TabInputText</span>

<div class="comment"><p>The tab represents a single text based resource.</p>
</div>

#### Constructors

<a name="TabInputText.TabInputText"></a><span class="ts" id=4717 data-target="#details-4717" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">TabInputText</span><span>(</span><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a><span>)</span><span>: </span><a class="type-ref" href="#TabInputText">TabInputText</a></span>
<div class="details collapse" id="details-4717">
<div class="comment"><p>Constructs a text tab input with the given URI.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>The URI of the tab.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#TabInputText">TabInputText</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="TabInputText.uri"></a><span class="ts" id=4719 data-target="#details-4719" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></span>
<div class="details collapse" id="details-4719">
<div class="comment"><p>The uri represented by the tab.</p>
</div>
</div>
