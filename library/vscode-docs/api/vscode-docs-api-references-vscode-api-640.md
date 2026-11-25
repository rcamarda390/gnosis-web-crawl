---
title: "VS Code API: <a name=\"TextEditor\"></a><span class=\"code-item\" id=334>TextEditor</span> (cont. 4)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TextEditor\"></a><span class=\"code-item\" id=334>TextEditor</span> (cont. 4)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-639.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-641.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TextEditor"></a><span class="code-item" id=334>TextEditor</span> (cont. 4).

## <a name="TextEditor"></a><span class="code-item" id=334>TextEditor</span> (cont. 4)

<a name="TextEditor.insertSnippet"></a><span class="ts" id=352 data-target="#details-352" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">insertSnippet</span><span>(</span><span class="ident">snippet</span><span>: </span><a class="type-ref" href="#SnippetString">SnippetString</a>, <span class="ident">location</span><span>?</span><span>: </span><a class="type-ref" href="#Range">Range</a> &#124; <a class="type-ref" href="#Position">Position</a> &#124; readonly <a class="type-ref" href="#Range">Range</a>[] &#124; readonly <a class="type-ref" href="#Position">Position</a>[], <span class="ident">options</span><span>?</span><span>: </span>{keepWhitespace: <span class="type-intrinsic">boolean</span>, undoStopAfter: <span class="type-intrinsic">boolean</span>, undoStopBefore: <span class="type-intrinsic">boolean</span>}<span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">boolean</span>&gt;</span>
<div class="details collapse" id="details-352">
<div class="comment"><p>Insert a <a href="#SnippetString">snippet</a> and put the editor into snippet mode. &quot;Snippet mode&quot;
means the editor adds placeholders and additional cursors so that the user can complete
or accept the snippet.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">snippet</span><span>: </span><a class="type-ref" href="#SnippetString">SnippetString</a></td><td><div class="comment"><p>The snippet to insert in this edit.</p>
</div></td></tr>

## <a name="TextEditor"></a><span class="code-item" id=334>TextEditor</span> (cont. 5)

<tr><td><span class="ident">location</span><span>?</span><span>: </span><a class="type-ref" href="#Range">Range</a> &#124; <a class="type-ref" href="#Position">Position</a> &#124; readonly <a class="type-ref" href="#Range">Range</a>[] &#124; readonly <a class="type-ref" href="#Position">Position</a>[]</td><td><div class="comment"><p>Position or range at which to insert the snippet, defaults to the current editor selection or selections.</p>
</div></td></tr>
<tr><td><span class="ident">options</span><span>?</span><span>: </span>{keepWhitespace: <span class="type-intrinsic">boolean</span>, undoStopAfter: <span class="type-intrinsic">boolean</span>, undoStopBefore: <span class="type-intrinsic">boolean</span>}</td><td><div class="comment"><p>The undo/redo behavior around this edit. By default, undo stops will be created before and after this edit.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">boolean</span>&gt;</td><td><div class="comment"><p>A promise that resolves with a value indicating if the snippet could be inserted. Note that the promise does not signal
that the snippet is completely filled-in or accepted.</p>
</div></td></tr>
</table>
</div>
</div>
