---
title: "VS Code API: <a name=\"NotebookDocumentWillSaveEvent\"></a><span class=\"code-item\" id=3795>NotebookDocumentWillSaveEvent</"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"NotebookDocumentWillSaveEvent\"></a><span class=\"code-item\" id=3795>NotebookDocumentWillSaveEvent</."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-437.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-439.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="NotebookDocumentWillSaveEvent"></a><span class="code-item" id=3795>NotebookDocumentWillSaveEvent</.

## <a name="NotebookDocumentWillSaveEvent"></a><span class="code-item" id=3795>NotebookDocumentWillSaveEvent</span>

<div class="comment"><p>An event that is fired when a <a href="#NotebookDocument">notebook document</a> will be saved.</p>
<p>To make modifications to the document before it is being saved, call the
<a href="#NotebookDocumentWillSaveEvent.waitUntil">waitUntil</a>-function with a thenable
that resolves to a <a href="#WorkspaceEdit">workspace edit</a>.</p>
</div>

#### Properties

<a name="NotebookDocumentWillSaveEvent.notebook"></a><span class="ts" id=3797 data-target="#details-3797" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">notebook</span><span>: </span><a class="type-ref" href="#NotebookDocument">NotebookDocument</a></span>
<div class="details collapse" id="details-3797">
<div class="comment"><p>The <a href="#NotebookDocument">notebook document</a> that will be saved.</p>
</div>
</div>

<a name="NotebookDocumentWillSaveEvent.reason"></a><span class="ts" id=3798 data-target="#details-3798" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">reason</span><span>: </span><a class="type-ref" href="#TextDocumentSaveReason">TextDocumentSaveReason</a></span>
<div class="details collapse" id="details-3798">
<div class="comment"><p>The reason why save was triggered.</p>
</div>
</div>

<a name="NotebookDocumentWillSaveEvent.token"></a><span class="ts" id=3796 data-target="#details-3796" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></span>
<div class="details collapse" id="details-3796">
<div class="comment"><p>A cancellation token.</p>
</div>
</div>

#### Methods

## <a name="NotebookDocumentWillSaveEvent"></a><span class="code-item" id=3795>NotebookDocumentWillSaveEvent</span> (cont. 1)

<a name="NotebookDocumentWillSaveEvent.waitUntil"></a><span class="ts" id=3800 data-target="#details-3800" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">waitUntil</span><span>(</span><span class="ident">thenable</span><span>: </span><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#WorkspaceEdit">WorkspaceEdit</a>&gt;<span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-3800">
<div class="comment"><p>Allows to pause the event loop and to apply <a href="#WorkspaceEdit">workspace edit</a>.
Edits of subsequent calls to this function will be applied in order. The
edits will be <em>ignored</em> if concurrent modifications of the notebook document happened.</p>
<p><em>Note:</em> This function can only be called during event dispatch and not
in an asynchronous manner:</p>
<pre class="shiki" data-lang="ts" shiki-themes dark-plus light-plus" style="--shiki-dark:#D4D4D4;--shiki-light:#000000;--shiki-dark-bg:#1E1E1E;--shiki-light-bg:#FFFFFF" tabindex="0"><code><span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">workspace</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26">onWillSaveNotebookDocument</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">(</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">event</span><span style="--shiki-dark:#569CD6;--shiki-light:#0000FF"> =></span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> {</span></span>
<span class="line"><span style="--shiki-dark:#6A9955;--shiki-light:#008000">  // async, will *throw* an error</span></span>
