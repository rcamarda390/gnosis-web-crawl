---
title: "VS Code API: <a name=\"MarkdownString\"></a><span class=\"code-item\" id=700>MarkdownString</span> (cont. 7)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"MarkdownString\"></a><span class=\"code-item\" id=700>MarkdownString</span> (cont. 7)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-401.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-403.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="MarkdownString"></a><span class="code-item" id=700>MarkdownString</span> (cont. 7).

## <a name="MarkdownString"></a><span class="code-item" id=700>MarkdownString</span> (cont. 7)

<a name="MarkdownString.appendCodeblock"></a><span class="ts" id=719 data-target="#details-719" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">appendCodeblock</span><span>(</span><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">language</span><span>?</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#MarkdownString">MarkdownString</a></span>
<div class="details collapse" id="details-719">
<div class="comment"><p>Appends the given string as codeblock using the provided language.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>A code snippet.</p>
</div></td></tr>
<tr><td><span class="ident">language</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>An optional <a href="#languages.getLanguages">language identifier</a>.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#MarkdownString">MarkdownString</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="MarkdownString"></a><span class="code-item" id=700>MarkdownString</span> (cont. 8)

<a name="MarkdownString.appendMarkdown"></a><span class="ts" id=716 data-target="#details-716" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">appendMarkdown</span><span>(</span><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#MarkdownString">MarkdownString</a></span>
<div class="details collapse" id="details-716">
<div class="comment"><p>Appends the given string &#39;as is&#39; to this markdown string. When <a href="#MarkdownString.supportThemeIcons">supportThemeIcons</a> is <code>true</code>, <a href="#ThemeIcon">ThemeIcons</a> in the <code>value</code> will be iconified.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>Markdown string.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#MarkdownString">MarkdownString</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="MarkdownString"></a><span class="code-item" id=700>MarkdownString</span> (cont. 9)

<a name="MarkdownString.appendText"></a><span class="ts" id=713 data-target="#details-713" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">appendText</span><span>(</span><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#MarkdownString">MarkdownString</a></span>
<div class="details collapse" id="details-713">
<div class="comment"><p>Appends and escapes the given string to this markdown string.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>Plain text.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#MarkdownString">MarkdownString</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
