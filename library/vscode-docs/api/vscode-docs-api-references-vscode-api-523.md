---
title: "VS Code API: <a name=\"SnippetString\"></a><span class=\"code-item\" id=1044>SnippetString</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"SnippetString\"></a><span class=\"code-item\" id=1044>SnippetString</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-522.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-524.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="SnippetString"></a><span class="code-item" id=1044>SnippetString</span> (cont. 1).

## <a name="SnippetString"></a><span class="code-item" id=1044>SnippetString</span> (cont. 1)

<a name="SnippetString.value"></a><span class="ts" id=1048 data-target="#details-1048" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-1048">
<div class="comment"><p>The snippet string.</p>
</div>
</div>

#### Methods

<a name="SnippetString.appendChoice"></a><span class="ts" id=1063 data-target="#details-1063" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">appendChoice</span><span>(</span><span class="ident">values</span><span>: </span>readonly <span class="type-intrinsic">string</span>[], <span class="ident">number</span><span>?</span><span>: </span><span class="type-intrinsic">number</span><span>)</span><span>: </span><a class="type-ref" href="#SnippetString">SnippetString</a></span>
<div class="details collapse" id="details-1063">
<div class="comment"><p>Builder-function that appends a choice (<code>${1|a,b,c|}</code>) to
the <a href="#SnippetString.value">value</a> of this snippet string.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">values</span><span>: </span>readonly <span class="type-intrinsic">string</span>[]</td><td><div class="comment"><p>The values for choices - the array of strings</p>
</div></td></tr>
<tr><td><span class="ident">number</span><span>?</span><span>: </span><span class="type-intrinsic">number</span></td><td><div class="comment"><p>The number of this tabstop, defaults to an auto-increment
value starting at 1.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#SnippetString">SnippetString</a></td><td><div class="comment"><p>This snippet string.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="SnippetString"></a><span class="code-item" id=1044>SnippetString</span> (cont. 2)

<a name="SnippetString.appendPlaceholder"></a><span class="ts" id=1056 data-target="#details-1056" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">appendPlaceholder</span><span>(</span><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span> &#124; (snippet: <a class="type-ref" href="#SnippetString">SnippetString</a>) =&gt; <span class="type-intrinsic">any</span>, <span class="ident">number</span><span>?</span><span>: </span><span class="type-intrinsic">number</span><span>)</span><span>: </span><a class="type-ref" href="#SnippetString">SnippetString</a></span>
<div class="details collapse" id="details-1056">
<div class="comment"><p>Builder-function that appends a placeholder (<code>${1:value}</code>) to
the <a href="#SnippetString.value">value</a> of this snippet string.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span> &#124; (snippet: <a class="type-ref" href="#SnippetString">SnippetString</a>) =&gt; <span class="type-intrinsic">any</span></td><td><div class="comment"><p>The value of this placeholder - either a string or a function
with which a nested snippet can be created.</p>
</div></td></tr>
<tr><td><span class="ident">number</span><span>?</span><span>: </span><span class="type-intrinsic">number</span></td><td><div class="comment"><p>The number of this tabstop, defaults to an auto-increment
value starting at 1.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#SnippetString">SnippetString</a></td><td><div class="comment"><p>This snippet string.</p>
</div></td></tr>
</table>
</div>
</div>
