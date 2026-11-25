---
title: "VS Code API: <a name=\"TextEditor\"></a><span class=\"code-item\" id=334>TextEditor</span> (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TextEditor\"></a><span class=\"code-item\" id=334>TextEditor</span> (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-638.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-640.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TextEditor"></a><span class="code-item" id=334>TextEditor</span> (cont. 2).

## <a name="TextEditor"></a><span class="code-item" id=334>TextEditor</span> (cont. 2)

<a name="TextEditor.edit"></a><span class="ts" id=342 data-target="#details-342" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">edit</span><span>(</span><span class="ident">callback</span><span>: </span>(editBuilder: <a class="type-ref" href="#TextEditorEdit">TextEditorEdit</a>) =&gt; <span class="type-intrinsic">void</span>, <span class="ident">options</span><span>?</span><span>: </span>{undoStopAfter: <span class="type-intrinsic">boolean</span>, undoStopBefore: <span class="type-intrinsic">boolean</span>}<span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">boolean</span>&gt;</span>
<div class="details collapse" id="details-342">
<div class="comment"><p>Perform an edit on the document associated with this text editor.</p>
<p>The given callback-function is invoked with an <a href="#TextEditorEdit">edit-builder</a> which must
be used to make edits. Note that the edit-builder is only valid while the
callback executes.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">callback</span><span>: </span>(editBuilder: <a class="type-ref" href="#TextEditorEdit">TextEditorEdit</a>) =&gt; <span class="type-intrinsic">void</span></td><td><div class="comment"><p>A function which can create edits using an <a href="#TextEditorEdit">edit-builder</a>.</p>
</div></td></tr>
<tr><td><span class="ident">options</span><span>?</span><span>: </span>{undoStopAfter: <span class="type-intrinsic">boolean</span>, undoStopBefore: <span class="type-intrinsic">boolean</span>}</td><td><div class="comment"><p>The undo/redo behavior around this edit. By default, undo stops will be created before and after this edit.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>

## <a name="TextEditor"></a><span class="code-item" id=334>TextEditor</span> (cont. 3)

<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">boolean</span>&gt;</td><td><div class="comment"><p>A promise that resolves with a value indicating if the edits could be applied.</p>
</div></td></tr>
</table>
</div>
</div>

<a name="TextEditor.hide"></a><span class="ts" id=372 data-target="#details-372" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">hide</span><span>(</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-372">
<div class="comment"><p>Hide the text editor.</p>
<ul>
<li><em>deprecated</em> - Use the command <code>workbench.action.closeActiveEditor</code> instead.
This method shows unexpected behavior and will be removed in the next major update.</li>
</ul>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
