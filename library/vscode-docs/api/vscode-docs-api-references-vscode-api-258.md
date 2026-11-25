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
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-257.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-259.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DocumentDropOrPasteEditKind"></a><span class="code-item" id=1556>DocumentDropOrPasteEditKind</span.

## <a name="DocumentDropOrPasteEditKind"></a><span class="code-item" id=1556>DocumentDropOrPasteEditKind</span> (cont. 2)

<a name="DocumentDropOrPasteEditKind.append"></a><span class="ts" id=1565 data-target="#details-1565" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">append</span><span>(</span><span>...</span><span class="ident">parts</span><span>: </span><span class="type-intrinsic">string</span>[]<span>)</span><span>: </span><a class="type-ref" href="#DocumentDropOrPasteEditKind">DocumentDropOrPasteEditKind</a></span>
<div class="details collapse" id="details-1565">
<div class="comment"><p>Create a new kind by appending additional scopes to the current kind.</p>
<p>Does not modify the current kind.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span>...</span><span class="ident">parts</span><span>: </span><span class="type-intrinsic">string</span>[]</td><td><div class="comment"></div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#DocumentDropOrPasteEditKind">DocumentDropOrPasteEditKind</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="DocumentDropOrPasteEditKind"></a><span class="code-item" id=1556>DocumentDropOrPasteEditKind</span> (cont. 3)

<a name="DocumentDropOrPasteEditKind.contains"></a><span class="ts" id=1571 data-target="#details-1571" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">contains</span><span>(</span><span class="ident">other</span><span>: </span><a class="type-ref" href="#DocumentDropOrPasteEditKind">DocumentDropOrPasteEditKind</a><span>)</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-1571">
<div class="comment"><p>Checks if <code>other</code> is a sub-kind of this <code>DocumentDropOrPasteEditKind</code>.</p>
<p>The kind <code>&quot;text.plain&quot;</code> for example contains <code>&quot;text.plain&quot;</code> and <code>&quot;text.plain.list&quot;</code>,
but not <code>&quot;text&quot;</code> or <code>&quot;unicorn.text.plain&quot;</code>.</p>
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
