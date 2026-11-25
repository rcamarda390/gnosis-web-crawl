---
title: "VS Code API: <a name=\"TextDocument\"></a><span class=\"code-item\" id=15>TextDocument</span> (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TextDocument\"></a><span class=\"code-item\" id=15>TextDocument</span> (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-625.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-627.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TextDocument"></a><span class="code-item" id=15>TextDocument</span> (cont. 2).

## <a name="TextDocument"></a><span class="code-item" id=15>TextDocument</span> (cont. 2)

<a name="TextDocument.isUntitled"></a><span class="ts" id=18 data-target="#details-18" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">isUntitled</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-18">
<div class="comment"><p>Is this document representing an untitled file which has never been saved yet. <em>Note</em> that
this does not mean the document will be saved to disk, use <a href="#Uri.scheme">Uri.scheme</a>
to figure out where a document will be <a href="#FileSystemProvider">saved</a>, e.g. <code>file</code>, <code>ftp</code> etc.</p>
</div>
</div>

<a name="TextDocument.languageId"></a><span class="ts" id=19 data-target="#details-19" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">languageId</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-19">
<div class="comment"><p>The identifier of the language associated with this document.</p>
</div>
</div>

<a name="TextDocument.lineCount"></a><span class="ts" id=27 data-target="#details-27" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">lineCount</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-27">
<div class="comment"><p>The number of lines in this document.</p>
</div>
</div>

## <a name="TextDocument"></a><span class="code-item" id=15>TextDocument</span> (cont. 3)

<a name="TextDocument.uri"></a><span class="ts" id=16 data-target="#details-16" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></span>
<div class="details collapse" id="details-16">
<div class="comment"><p>The associated uri for this document.</p>
<p><em>Note</em> that most documents use the <code>file</code>-scheme, which means they are files on disk. However, <strong>not</strong> all documents are
saved on disk and therefore the <code>scheme</code> must be checked before trying to access the underlying file or siblings on disk.</p>
<p><em>See also</em></p>
<ul>
<li><a href="#FileSystemProvider">FileSystemProvider</a></li>
<li><a href="#TextDocumentContentProvider">TextDocumentContentProvider</a></li>
</ul>
</div>
</div>

<a name="TextDocument.version"></a><span class="ts" id=21 data-target="#details-21" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">version</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-21">
<div class="comment"><p>The version number of this document (it will strictly increase after each
change, including undo/redo).</p>
</div>
</div>

#### Methods
