---
title: "VS Code API: <a name=\"TreeView\"></a><span class=\"code-item\" id=2967>TreeView&lt;T&gt;</span> (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TreeView\"></a><span class=\"code-item\" id=2967>TreeView&lt;T&gt;</span> (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-674.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-676.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TreeView"></a><span class="code-item" id=2967>TreeView&lt;T&gt;</span> (cont. 2).

## <a name="TreeView"></a><span class="code-item" id=2967>TreeView&lt;T&gt;</span> (cont. 2)

<a name="TreeView.description"></a><span class="ts" id=2978 data-target="#details-2978" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">description</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-2978">
<div class="comment"><p>An optional human-readable description which is rendered less prominently in the title of the view.
Setting the title description to null, undefined, or empty string will remove the description from the view.</p>
</div>
</div>

<a name="TreeView.message"></a><span class="ts" id=2976 data-target="#details-2976" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">message</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-2976">
<div class="comment"><p>An optional human-readable message that will be rendered in the view.
Setting the message to null, undefined, or empty string will remove the message from the view.</p>
</div>
</div>

<a name="TreeView.selection"></a><span class="ts" id=2971 data-target="#details-2971" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">selection</span><span>: </span>readonly <span class="type-ref">T</span>[]</span>
<div class="details collapse" id="details-2971">
<div class="comment"><p>Currently selected elements.</p>
</div>
</div>

## <a name="TreeView"></a><span class="code-item" id=2967>TreeView&lt;T&gt;</span> (cont. 3)

<a name="TreeView.title"></a><span class="ts" id=2977 data-target="#details-2977" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">title</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-2977">
<div class="comment"><p>The tree view title is initially taken from the extension package.json
Changes to the title property will be properly reflected in the UI in the title of the view.</p>
</div>
</div>

<a name="TreeView.visible"></a><span class="ts" id=2973 data-target="#details-2973" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">visible</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-2973">
<div class="comment"><p><code>true</code> if the <a href="#TreeView">tree view</a> is visible otherwise <code>false</code>.</p>
</div>
</div>

#### Methods

<a name="TreeView.dispose"></a><span class="ts" id=2989 data-target="#details-2989" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">dispose</span><span>(</span><span>)</span><span>: </span><span class="type-intrinsic">any</span></span>
<div class="details collapse" id="details-2989">
<div class="comment"><p>Dispose this object.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">any</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
