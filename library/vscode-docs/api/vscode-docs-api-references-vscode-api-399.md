---
title: "VS Code API: <a name=\"MarkdownString\"></a><span class=\"code-item\" id=700>MarkdownString</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"MarkdownString\"></a><span class=\"code-item\" id=700>MarkdownString</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-398.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-400.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="MarkdownString"></a><span class="code-item" id=700>MarkdownString</span> (cont. 1).

## <a name="MarkdownString"></a><span class="code-item" id=700>MarkdownString</span> (cont. 1)

<a name="MarkdownString.MarkdownString"></a><span class="ts" id=702 data-target="#details-702" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">MarkdownString</span><span>(</span><span class="ident">value</span><span>?</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">supportThemeIcons</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span><span>)</span><span>: </span><a class="type-ref" href="#MarkdownString">MarkdownString</a></span>
<div class="details collapse" id="details-702">
<div class="comment"><p>Creates a new markdown string with the given value.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">value</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>Optional, initial value.</p>
</div></td></tr>
<tr><td><span class="ident">supportThemeIcons</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></td><td><div class="comment"><p>Optional, Specifies whether <a href="#ThemeIcon">ThemeIcons</a> are supported within the <a href="#MarkdownString">MarkdownString</a>.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#MarkdownString">MarkdownString</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

## <a name="MarkdownString"></a><span class="code-item" id=700>MarkdownString</span> (cont. 2)

<a name="MarkdownString.baseUri"></a><span class="ts" id=711 data-target="#details-711" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">baseUri</span><span>?</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></span>
<div class="details collapse" id="details-711">
<div class="comment"><p>Uri that relative paths are resolved relative to.</p>
<p>If the <code>baseUri</code> ends with <code>/</code>, it is considered a directory and relative paths in the markdown are resolved relative to that directory:</p>
<pre class="shiki" data-lang="ts" shiki-themes dark-plus light-plus" style="--shiki-dark:#D4D4D4;--shiki-light:#000000;--shiki-dark-bg:#1E1E1E;--shiki-light-bg:#FFFFFF" tabindex="0"><code><span class="line"><span style="--shiki-dark:#569CD6;--shiki-light:#0000FF">const</span><span style="--shiki-dark:#4FC1FF;--shiki-light:#0070C1"> md</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> = </span><span style="--shiki-dark:#569CD6;--shiki-light:#0000FF">new</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080"> vscode</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26">MarkdownString</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">(</span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">[link](https://code.visualstudio.com/api/references/file.js)</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">);</span></span>
