---
title: "VS Code API: <a name=\"ViewColumn\"></a><span class=\"code-item\" id=1827>ViewColumn</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"ViewColumn\"></a><span class=\"code-item\" id=1827>ViewColumn</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-693.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-695.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="ViewColumn"></a><span class="code-item" id=1827>ViewColumn</span> (cont. 1).

## <a name="ViewColumn"></a><span class="code-item" id=1827>ViewColumn</span> (cont. 1)

<a name="ViewColumn.Two"></a><span class="ts" id=1831 data-target="#details-1831" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Two</span><span>: </span><span class="type-literal">2</span></span>
<div class="details collapse" id="details-1831">
<div class="comment"><p>The second editor column.</p>
</div>
</div>

<a name="ViewColumn.Three"></a><span class="ts" id=1832 data-target="#details-1832" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Three</span><span>: </span><span class="type-literal">3</span></span>
<div class="details collapse" id="details-1832">
<div class="comment"><p>The third editor column.</p>
</div>
</div>

<a name="ViewColumn.Four"></a><span class="ts" id=1833 data-target="#details-1833" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Four</span><span>: </span><span class="type-literal">4</span></span>
<div class="details collapse" id="details-1833">
<div class="comment"><p>The fourth editor column.</p>
</div>
</div>

<a name="ViewColumn.Five"></a><span class="ts" id=1834 data-target="#details-1834" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Five</span><span>: </span><span class="type-literal">5</span></span>
<div class="details collapse" id="details-1834">
<div class="comment"><p>The fifth editor column.</p>
</div>
</div>

<a name="ViewColumn.Six"></a><span class="ts" id=1835 data-target="#details-1835" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Six</span><span>: </span><span class="type-literal">6</span></span>
<div class="details collapse" id="details-1835">
<div class="comment"><p>The sixth editor column.</p>
</div>
</div>

## <a name="ViewColumn"></a><span class="code-item" id=1827>ViewColumn</span> (cont. 2)

<a name="ViewColumn.Seven"></a><span class="ts" id=1836 data-target="#details-1836" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Seven</span><span>: </span><span class="type-literal">7</span></span>
<div class="details collapse" id="details-1836">
<div class="comment"><p>The seventh editor column.</p>
</div>
</div>

<a name="ViewColumn.Eight"></a><span class="ts" id=1837 data-target="#details-1837" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Eight</span><span>: </span><span class="type-literal">8</span></span>
<div class="details collapse" id="details-1837">
<div class="comment"><p>The eighth editor column.</p>
</div>
</div>

<a name="ViewColumn.Nine"></a><span class="ts" id=1838 data-target="#details-1838" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Nine</span><span>: </span><span class="type-literal">9</span></span>
<div class="details collapse" id="details-1838">
<div class="comment"><p>The ninth editor column.</p>
</div>
</div>

## <a name="Webview"></a><span class="code-item" id=2433>Webview</span>

<div class="comment"><p>Displays html content, similarly to an iframe.</p>
</div>

#### Events

<a name="Webview.onDidReceiveMessage"></a><span class="ts" id=2436 data-target="#details-2436" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidReceiveMessage</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<span class="type-intrinsic">any</span>&gt;</span>
<div class="details collapse" id="details-2436">
<div class="comment"><p>Fired when the webview content posts a message.</p>
<p>Webview content can post strings or json serializable objects back to an extension. They cannot
post <code>Blob</code>, <code>File</code>, <code>ImageData</code> and other DOM specific objects since the extension that receives the
message does not run in a browser environment.</p>
</div>
</div>

#### Properties
