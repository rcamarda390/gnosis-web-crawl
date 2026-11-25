---
title: "VS Code API: <a name=\"NotebookCellStatusBarItem\"></a><span class=\"code-item\" id=3972>NotebookCellStatusBarItem</span> (c"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"NotebookCellStatusBarItem\"></a><span class=\"code-item\" id=3972>NotebookCellStatusBarItem</span> (c."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-424.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-426.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="NotebookCellStatusBarItem"></a><span class="code-item" id=3972>NotebookCellStatusBarItem</span> (c.

## <a name="NotebookCellStatusBarItem"></a><span class="code-item" id=3972>NotebookCellStatusBarItem</span> (cont. 2)

<a name="NotebookCellStatusBarItem.priority"></a><span class="ts" id=3981 data-target="#details-3981" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">priority</span><span>?</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-3981">
<div class="comment"><p>The priority of the item. A higher value item will be shown more to the left.</p>
</div>
</div>

<a name="NotebookCellStatusBarItem.text"></a><span class="ts" id=3977 data-target="#details-3977" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">text</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-3977">
<div class="comment"><p>The text to show for the item.</p>
</div>
</div>

<a name="NotebookCellStatusBarItem.tooltip"></a><span class="ts" id=3980 data-target="#details-3980" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">tooltip</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-3980">
<div class="comment"><p>A tooltip to show when the item is hovered.</p>
</div>
</div>

## <a name="NotebookCellStatusBarItemProvider"></a><span class="code-item" id=3983>NotebookCellStatusBarItemProvider</span>

<div class="comment"><p>A provider that can contribute items to the status bar that appears below a cell&#39;s editor.</p>
</div>

#### Events

<a name="NotebookCellStatusBarItemProvider.onDidChangeCellStatusBarItems"></a><span class="ts" id=3984 data-target="#details-3984" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeCellStatusBarItems</span><span>?</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-3984">
<div class="comment"><p>An optional event to signal that statusbar items have changed. The provide method will be called again.</p>
</div>
</div>

#### Methods

## <a name="NotebookCellStatusBarItemProvider"></a><span class="code-item" id=3983>NotebookCellStatusBarItemProvider</span> (cont. 1)

<a name="NotebookCellStatusBarItemProvider.provideCellStatusBarItems"></a><span class="ts" id=3986 data-target="#details-3986" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">provideCellStatusBarItems</span><span>(</span><span class="ident">cell</span><span>: </span><a class="type-ref" href="#NotebookCell">NotebookCell</a>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#NotebookCellStatusBarItem">NotebookCellStatusBarItem</a> &#124; <a class="type-ref" href="#NotebookCellStatusBarItem">NotebookCellStatusBarItem</a>[]&gt;</span>
<div class="details collapse" id="details-3986">
<div class="comment"><p>The provider will be called when the cell scrolls into view, when its content, outputs, language, or metadata change, and when it changes execution state.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">cell</span><span>: </span><a class="type-ref" href="#NotebookCell">NotebookCell</a></td><td><div class="comment"><p>The cell for which to return items.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A token triggered if this request should be cancelled.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
