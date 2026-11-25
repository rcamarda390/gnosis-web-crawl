---
title: "VS Code API: <a name=\"NotebookDocument\"></a><span class=\"code-item\" id=3754>NotebookDocument</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"NotebookDocument\"></a><span class=\"code-item\" id=3754>NotebookDocument</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-431.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-433.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="NotebookDocument"></a><span class="code-item" id=3754>NotebookDocument</span>.

## <a name="NotebookDocument"></a><span class="code-item" id=3754>NotebookDocument</span>

<div class="comment"><p>Represents a notebook which itself is a sequence of <a href="#NotebookCell">code or markup cells</a>. Notebook documents are
created from <a href="#NotebookData">notebook data</a>.</p>
</div>

#### Properties

<a name="NotebookDocument.cellCount"></a><span class="ts" id=3765 data-target="#details-3765" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">cellCount</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-3765">
<div class="comment"><p>The number of cells in the notebook.</p>
</div>
</div>

<a name="NotebookDocument.isClosed"></a><span class="ts" id=3760 data-target="#details-3760" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">isClosed</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-3760">
<div class="comment"><p><code>true</code> if the notebook has been closed. A closed notebook isn&#39;t synchronized anymore
and won&#39;t be re-used when the same resource is opened again.</p>
</div>
</div>

<a name="NotebookDocument.isDirty"></a><span class="ts" id=3758 data-target="#details-3758" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">isDirty</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-3758">
<div class="comment"><p><code>true</code> if there are unpersisted changes.</p>
</div>
</div>

<a name="NotebookDocument.isUntitled"></a><span class="ts" id=3759 data-target="#details-3759" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">isUntitled</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-3759">
<div class="comment"><p>Is this notebook representing an untitled file which has not been saved yet.</p>
</div>
</div>

## <a name="NotebookDocument"></a><span class="code-item" id=3754>NotebookDocument</span> (cont. 1)

<a name="NotebookDocument.metadata"></a><span class="ts" id=3761 data-target="#details-3761" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">metadata</span><span>: </span></span>
<div class="details collapse" id="details-3761">
<div class="comment"><p>Arbitrary metadata for this notebook. Can be anything but must be JSON-stringifyable.</p>
</div>
</div>

<a name="NotebookDocument.notebookType"></a><span class="ts" id=3756 data-target="#details-3756" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">notebookType</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-3756">
<div class="comment"><p>The type of notebook.</p>
</div>
</div>

<a name="NotebookDocument.uri"></a><span class="ts" id=3755 data-target="#details-3755" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></span>
<div class="details collapse" id="details-3755">
<div class="comment"><p>The associated uri for this notebook.</p>
<p><em>Note</em> that most notebooks use the <code>file</code>-scheme, which means they are files on disk. However, <strong>not</strong> all notebooks are
saved on disk and therefore the <code>scheme</code> must be checked before trying to access the underlying file or siblings on disk.</p>
<p><em>See also</em>
<a href="#FileSystemProvider">FileSystemProvider</a></p>
</div>
</div>

<a name="NotebookDocument.version"></a><span class="ts" id=3757 data-target="#details-3757" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">version</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-3757">
<div class="comment"><p>The version number of this notebook (it will strictly increase after each
change, including undo/redo).</p>
</div>
</div>
