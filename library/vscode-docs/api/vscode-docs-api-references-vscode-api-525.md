---
title: "VS Code API: <a name=\"SnippetString\"></a><span class=\"code-item\" id=1044>SnippetString</span> (cont. 5)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"SnippetString\"></a><span class=\"code-item\" id=1044>SnippetString</span> (cont. 5)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-524.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-526.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="SnippetString"></a><span class="code-item" id=1044>SnippetString</span> (cont. 5).

## <a name="SnippetString"></a><span class="code-item" id=1044>SnippetString</span> (cont. 5)

<a name="SnippetString.appendVariable"></a><span class="ts" id=1067 data-target="#details-1067" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">appendVariable</span><span>(</span><span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">defaultValue</span><span>: </span><span class="type-intrinsic">string</span> &#124; (snippet: <a class="type-ref" href="#SnippetString">SnippetString</a>) =&gt; <span class="type-intrinsic">any</span><span>)</span><span>: </span><a class="type-ref" href="#SnippetString">SnippetString</a></span>
<div class="details collapse" id="details-1067">
<div class="comment"><p>Builder-function that appends a variable (<code>${VAR}</code>) to
the <a href="#SnippetString.value">value</a> of this snippet string.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The name of the variable - excluding the <code>$</code>.</p>
</div></td></tr>
<tr><td><span class="ident">defaultValue</span><span>: </span><span class="type-intrinsic">string</span> &#124; (snippet: <a class="type-ref" href="#SnippetString">SnippetString</a>) =&gt; <span class="type-intrinsic">any</span></td><td><div class="comment"><p>The default value which is used when the variable name cannot
be resolved - either a string or a function with which a nested snippet can be created.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#SnippetString">SnippetString</a></td><td><div class="comment"><p>This snippet string.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="SnippetTextEdit"></a><span class="code-item" id=914>SnippetTextEdit</span>

<div class="comment"><p>A snippet edit represents an interactive edit that is performed by
the editor.</p>
<p><em>Note</em> that a snippet edit can always be performed as a normal <a href="#TextEdit">text edit</a>.
This will happen when no matching editor is open or when a <a href="#WorkspaceEdit">workspace edit</a>
contains snippet edits for multiple files. In that case only those that match the active editor
will be performed as snippet edits and the others as normal text edits.</p>
</div>

#### Static

<a name="SnippetTextEdit.insert"></a><span class="ts" id=920 data-target="#details-920" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">insert</span><span>(</span><span class="ident">position</span><span>: </span><a class="type-ref" href="#Position">Position</a>, <span class="ident">snippet</span><span>: </span><a class="type-ref" href="#SnippetString">SnippetString</a><span>)</span><span>: </span><a class="type-ref" href="#SnippetTextEdit">SnippetTextEdit</a></span>
<div class="details collapse" id="details-920">
<div class="comment"><p>Utility to create an insert snippet edit.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">position</span><span>: </span><a class="type-ref" href="#Position">Position</a></td><td><div class="comment"><p>A position, will become an empty range.</p>
</div></td></tr>
<tr><td><span class="ident">snippet</span><span>: </span><a class="type-ref" href="#SnippetString">SnippetString</a></td><td><div class="comment"><p>A snippet string.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#SnippetTextEdit">SnippetTextEdit</a></td><td><div class="comment"><p>A new snippet edit object.</p>
</div></td></tr>
</table>
</div>
</div>
