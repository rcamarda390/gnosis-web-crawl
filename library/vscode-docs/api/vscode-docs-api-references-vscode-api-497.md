---
title: "VS Code API: <a name=\"RelativePattern\"></a><span class=\"code-item\" id=573>RelativePattern</span> (cont. 3)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"RelativePattern\"></a><span class=\"code-item\" id=573>RelativePattern</span> (cont. 3)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-496.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-498.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="RelativePattern"></a><span class="code-item" id=573>RelativePattern</span> (cont. 3).

## <a name="RelativePattern"></a><span class="code-item" id=573>RelativePattern</span> (cont. 3)

<span class="line"><span style="--shiki-dark:#569CD6;--shiki-light:#0000FF">  const</span><span style="--shiki-dark:#4FC1FF;--shiki-light:#0070C1"> pattern2</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> = </span><span style="--shiki-dark:#569CD6;--shiki-light:#0000FF">new</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080"> vscode</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26">RelativePattern</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">(</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">folder</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">, </span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">'someFolder/*.ts'</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">);</span></span>
<span class="line"><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">}</span></span>
<span class="line"></span></code></pre>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">base</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#Uri">Uri</a> &#124; <a class="type-ref" href="#WorkspaceFolder">WorkspaceFolder</a></td><td><div class="comment"><p>A base to which this pattern will be matched against relatively. It is recommended
to pass in a <a href="#WorkspaceFolder">workspace folder</a> if the pattern should match inside the workspace.
Otherwise, a uri or string should only be used if the pattern is for a file path outside the workspace.</p>
</div></td></tr>
<tr><td><span class="ident">pattern</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>A file glob pattern like <code>*.{ts,js}</code> that will be matched on paths relative to the base.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>

## <a name="RelativePattern"></a><span class="code-item" id=573>RelativePattern</span> (cont. 4)

<tr><td><a class="type-ref" href="#RelativePattern">RelativePattern</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="RelativePattern.base"></a><span class="ts" id=579 data-target="#details-579" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">base</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-579">
<div class="comment"><p>A base file path to which this pattern will be matched against relatively.</p>
<p>This matches the <code>fsPath</code> value of <a href="#RelativePattern.baseUri">RelativePattern.baseUri</a>.</p>
<p><em>Note:</em> updating this value will update <a href="#RelativePattern.baseUri">RelativePattern.baseUri</a> to
be a uri with <code>file</code> scheme.</p>
<ul>
<li><em>deprecated</em> - This property is deprecated, please use <a href="#RelativePattern.baseUri">RelativePattern.baseUri</a> instead.</li>
</ul>
</div>
</div>

<a name="RelativePattern.baseUri"></a><span class="ts" id=578 data-target="#details-578" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">baseUri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></span>
<div class="details collapse" id="details-578">
<div class="comment"><p>A base file path to which this pattern will be matched against relatively. The
file path must be absolute, should not have any trailing path separators and
not include any relative segments (<code>.</code> or <code>..</code>).</p>
</div>
</div>
