---
title: "VS Code API: <a name=\"DocumentDropOrPasteEditKind\"></a><span class=\"code-item\" id=1556>DocumentDropOrPasteEditKind</span"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"DocumentDropOrPasteEditKind\"></a><span class=\"code-item\" id=1556>DocumentDropOrPasteEditKind</span."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-258.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-260.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DocumentDropOrPasteEditKind"></a><span class="code-item" id=1556>DocumentDropOrPasteEditKind</span.

## <a name="DocumentDropOrPasteEditKind"></a><span class="code-item" id=1556>DocumentDropOrPasteEditKind</span> (cont. 4)

<a name="DocumentDropOrPasteEditKind.intersects"></a><span class="ts" id=1568 data-target="#details-1568" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">intersects</span><span>(</span><span class="ident">other</span><span>: </span><a class="type-ref" href="#DocumentDropOrPasteEditKind">DocumentDropOrPasteEditKind</a><span>)</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-1568">
<div class="comment"><p>Checks if this kind intersects <code>other</code>.</p>
<p>The kind <code>&quot;text.plain&quot;</code> for example intersects <code>text</code>, <code>&quot;text.plain&quot;</code> and <code>&quot;text.plain.list&quot;</code>,
but not <code>&quot;unicorn&quot;</code>, or <code>&quot;textUnicorn.plain&quot;</code>.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">other</span><span>: </span><a class="type-ref" href="#DocumentDropOrPasteEditKind">DocumentDropOrPasteEditKind</a></td><td><div class="comment"><p>Kind to check.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">boolean</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="DocumentFilter"></a><span class="code-item" id=582>DocumentFilter</span>

<div class="comment"><p>A document filter denotes a document by different properties like
the <a href="#TextDocument.languageId">language</a>, the <a href="#Uri.scheme">scheme</a> of
its resource, or a glob-pattern that is applied to the <a href="#TextDocument.fileName">path</a>.</p>
<p><strong>Example</strong></p>
<pre class="shiki" data-lang="ts" shiki-themes dark-plus light-plus" style="--shiki-dark:#D4D4D4;--shiki-light:#000000;--shiki-dark-bg:#1E1E1E;--shiki-light-bg:#FFFFFF" tabindex="0"><code><span class="line"><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">{ </span><span style="--shiki-dark:#C8C8C8;--shiki-light:#000000">language</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">: </span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">'typescript'</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">, </span><span style="--shiki-dark:#C8C8C8;--shiki-light:#000000">scheme</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">: </span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">'file'</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> }</span></span></code></pre>
<p><strong>Example</strong></p>

## <a name="DocumentFilter"></a><span class="code-item" id=582>DocumentFilter</span> (cont. 1)

<pre class="shiki" data-lang="ts" shiki-themes dark-plus light-plus" style="--shiki-dark:#D4D4D4;--shiki-light:#000000;--shiki-dark-bg:#1E1E1E;--shiki-light-bg:#FFFFFF" tabindex="0"><code><span class="line"><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">{ </span><span style="--shiki-dark:#C8C8C8;--shiki-light:#000000">language</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">: </span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">'json'</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">, </span><span style="--shiki-dark:#C8C8C8;--shiki-light:#000000">pattern</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">: </span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">'**/package.json'</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> }</span></span></code></pre>
</div>

#### Properties

<a name="DocumentFilter.language"></a><span class="ts" id=583 data-target="#details-583" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">language</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-583">
<div class="comment"><p>A language id, like <code>typescript</code>.</p>
</div>
</div>
