---
title: "VS Code API: window (cont. 14)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: window (cont. 14)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-74.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-76.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: window (cont. 14).

## window (cont. 14)

<a name="window.createStatusBarItem"></a><span class="ts" id=2809 data-target="#details-2809" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">createStatusBarItem</span><span>(</span><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">alignment</span><span>?</span><span>: </span><a class="type-ref" href="#StatusBarAlignment">StatusBarAlignment</a>, <span class="ident">priority</span><span>?</span><span>: </span><span class="type-intrinsic">number</span><span>)</span><span>: </span><a class="type-ref" href="#StatusBarItem">StatusBarItem</a></span>
<div class="details collapse" id="details-2809">
<div class="comment"><p>Creates a status bar <a href="#StatusBarItem">item</a>.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The identifier of the item. Must be unique within the extension.</p>
</div></td></tr>
<tr><td><span class="ident">alignment</span><span>?</span><span>: </span><a class="type-ref" href="#StatusBarAlignment">StatusBarAlignment</a></td><td><div class="comment"><p>The alignment of the item.</p>
</div></td></tr>
<tr><td><span class="ident">priority</span><span>?</span><span>: </span><span class="type-intrinsic">number</span></td><td><div class="comment"><p>The priority of the item. Higher values mean the item should be shown more to the left.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#StatusBarItem">StatusBarItem</a></td><td><div class="comment"><p>A new status bar item.</p>
</div></td></tr>
</table>
</div>
</div>

## window (cont. 15)

<a name="window.createStatusBarItem"></a><span class="ts" id=2813 data-target="#details-2813" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">createStatusBarItem</span><span>(</span><span class="ident">alignment</span><span>?</span><span>: </span><a class="type-ref" href="#StatusBarAlignment">StatusBarAlignment</a>, <span class="ident">priority</span><span>?</span><span>: </span><span class="type-intrinsic">number</span><span>)</span><span>: </span><a class="type-ref" href="#StatusBarItem">StatusBarItem</a></span>
<div class="details collapse" id="details-2813">
<div class="comment"><p>Creates a status bar <a href="#StatusBarItem">item</a>.</p>
<p><em>See also</em>
<a href="#window.createStatusBarItem">createStatusBarItem</a> for creating a status bar item with an identifier.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">alignment</span><span>?</span><span>: </span><a class="type-ref" href="#StatusBarAlignment">StatusBarAlignment</a></td><td><div class="comment"><p>The alignment of the item.</p>
</div></td></tr>
<tr><td><span class="ident">priority</span><span>?</span><span>: </span><span class="type-intrinsic">number</span></td><td><div class="comment"><p>The priority of the item. Higher values mean the item should be shown more to the left.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#StatusBarItem">StatusBarItem</a></td><td><div class="comment"><p>A new status bar item.</p>
</div></td></tr>
</table>
</div>
</div>
