---
title: "VS Code API: <a name=\"SnippetString\"></a><span class=\"code-item\" id=1044>SnippetString</span> (cont. 3)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"SnippetString\"></a><span class=\"code-item\" id=1044>SnippetString</span> (cont. 3)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-523.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-525.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="SnippetString"></a><span class="code-item" id=1044>SnippetString</span> (cont. 3).

## <a name="SnippetString"></a><span class="code-item" id=1044>SnippetString</span> (cont. 3)

<a name="SnippetString.appendTabstop"></a><span class="ts" id=1053 data-target="#details-1053" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">appendTabstop</span><span>(</span><span class="ident">number</span><span>?</span><span>: </span><span class="type-intrinsic">number</span><span>)</span><span>: </span><a class="type-ref" href="#SnippetString">SnippetString</a></span>
<div class="details collapse" id="details-1053">
<div class="comment"><p>Builder-function that appends a tabstop (<code>$1</code>, <code>$2</code> etc) to
the <a href="#SnippetString.value">value</a> of this snippet string.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">number</span><span>?</span><span>: </span><span class="type-intrinsic">number</span></td><td><div class="comment"><p>The number of this tabstop, defaults to an auto-increment
value starting at 1.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#SnippetString">SnippetString</a></td><td><div class="comment"><p>This snippet string.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="SnippetString"></a><span class="code-item" id=1044>SnippetString</span> (cont. 4)

<a name="SnippetString.appendText"></a><span class="ts" id=1050 data-target="#details-1050" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">appendText</span><span>(</span><span class="ident">string</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#SnippetString">SnippetString</a></span>
<div class="details collapse" id="details-1050">
<div class="comment"><p>Builder-function that appends the given string to
the <a href="#SnippetString.value">value</a> of this snippet string.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">string</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>A value to append &#39;as given&#39;. The string will be escaped.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#SnippetString">SnippetString</a></td><td><div class="comment"><p>This snippet string.</p>
</div></td></tr>
</table>
</div>
</div>
