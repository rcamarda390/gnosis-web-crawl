---
title: "VS Code API: <a name=\"Uri\"></a><span class=\"code-item\" id=391>Uri</span> (cont. 11)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"Uri\"></a><span class=\"code-item\" id=391>Uri</span> (cont. 11)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-689.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-691.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="Uri"></a><span class="code-item" id=391>Uri</span> (cont. 11).

## <a name="Uri"></a><span class="code-item" id=391>Uri</span> (cont. 11)

<a name="Uri.path"></a><span class="ts" id=421 data-target="#details-421" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">path</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-421">
<div class="comment"><p>Path is the <code>/some/path</code> part of <code>http://www.example.com/some/path?query#fragment</code>.</p>
</div>
</div>

<a name="Uri.query"></a><span class="ts" id=422 data-target="#details-422" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">query</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-422">
<div class="comment"><p>Query is the <code>query</code> part of <code>http://www.example.com/some/path?query#fragment</code>.</p>
</div>
</div>

<a name="Uri.scheme"></a><span class="ts" id=419 data-target="#details-419" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">scheme</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-419">
<div class="comment"><p>Scheme is the <code>http</code> part of <code>http://www.example.com/some/path?query#fragment</code>.
The part before the first colon.</p>
</div>
</div>

#### Methods

## <a name="Uri"></a><span class="code-item" id=391>Uri</span> (cont. 12)

<a name="Uri.toJSON"></a><span class="ts" id=438 data-target="#details-438" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">toJSON</span><span>(</span><span>)</span><span>: </span><span class="type-intrinsic">any</span></span>
<div class="details collapse" id="details-438">
<div class="comment"><p>Returns a JSON representation of this Uri.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">any</span></td><td><div class="comment"><p>An object.</p>
</div></td></tr>
</table>
</div>
</div>
