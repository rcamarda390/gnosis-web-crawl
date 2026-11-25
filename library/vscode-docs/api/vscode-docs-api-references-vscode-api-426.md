---
title: "VS Code API: <a name=\"NotebookCellStatusBarItemProvider\"></a><span class=\"code-item\" id=3983>NotebookCellStatusBarItemPr"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"NotebookCellStatusBarItemProvider\"></a><span class=\"code-item\" id=3983>NotebookCellStatusBarItemPr."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-425.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-427.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="NotebookCellStatusBarItemProvider"></a><span class="code-item" id=3983>NotebookCellStatusBarItemPr.

## <a name="NotebookCellStatusBarItemProvider"></a><span class="code-item" id=3983>NotebookCellStatusBarItemProvider</span> (cont. 2)

<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#NotebookCellStatusBarItem">NotebookCellStatusBarItem</a> &#124; <a class="type-ref" href="#NotebookCellStatusBarItem">NotebookCellStatusBarItem</a>[]&gt;</td><td><div class="comment"><p>One or more <a href="#NotebookCellStatusBarItem">cell statusbar items</a></p>
</div></td></tr>
</table>
</div>
</div>

## <a name="NotebookController"></a><span class="code-item" id=3908>NotebookController</span>

<div class="comment"><p>A notebook controller represents an entity that can execute notebook cells. This is often referred to as a kernel.</p>
<p>There can be multiple controllers and the editor will let users choose which controller to use for a certain notebook. The
<a href="#NotebookController.notebookType">notebookType</a>-property defines for what kind of notebooks a controller is for and
the <a href="#NotebookController.updateNotebookAffinity">updateNotebookAffinity</a>-function allows controllers to set a preference
for specific notebook documents. When a controller has been selected its
<a href="#NotebookController.onDidChangeSelectedNotebooks">onDidChangeSelectedNotebooks</a>-event fires.</p>
<p>When a cell is being run the editor will invoke the <a href="#NotebookController.executeHandler">executeHandler</a> and a controller
is expected to create and finalize a <a href="#NotebookCellExecution">notebook cell execution</a>. However, controllers are also free
to create executions by themselves.</p>
</div>

#### Events

## <a name="NotebookController"></a><span class="code-item" id=3908>NotebookController</span> (cont. 1)

<a name="NotebookController.onDidChangeSelectedNotebooks"></a><span class="ts" id=3929 data-target="#details-3929" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeSelectedNotebooks</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;{notebook: <a class="type-ref" href="#NotebookDocument">NotebookDocument</a>, selected: <span class="type-intrinsic">boolean</span>}&gt;</span>
<div class="details collapse" id="details-3929">
<div class="comment"><p>An event that fires whenever a controller has been selected or un-selected for a notebook document.</p>
<p>There can be multiple controllers for a notebook and in that case a controllers needs to be <em>selected</em>. This is a user gesture
and happens either explicitly or implicitly when interacting with a notebook for which a controller was <em>suggested</em>. When possible,
the editor <em>suggests</em> a controller that is most likely to be <em>selected</em>.</p>
<p><em>Note</em> that controller selection is persisted (by the controllers <a href="#NotebookController.id">id</a>) and restored as soon as a
controller is re-created or as a notebook is <a href="#workspace.onDidOpenNotebookDocument">opened</a>.</p>
</div>
</div>

#### Properties

<a name="NotebookController.description"></a><span class="ts" id=3913 data-target="#details-3913" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">description</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-3913">
<div class="comment"><p>The human-readable description which is rendered less prominent.</p>
</div>
</div>

## <a name="NotebookController"></a><span class="code-item" id=3908>NotebookController</span> (cont. 2)

<a name="NotebookController.detail"></a><span class="ts" id=3914 data-target="#details-3914" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">detail</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-3914">
<div class="comment"><p>The human-readable detail which is rendered less prominent.</p>
</div>
</div>
