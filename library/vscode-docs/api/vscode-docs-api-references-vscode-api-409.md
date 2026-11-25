---
title: "VS Code API: <a name=\"Memento\"></a><span class=\"code-item\" id=2088>Memento</span> (cont. 3)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"Memento\"></a><span class=\"code-item\" id=2088>Memento</span> (cont. 3)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-408.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-410.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="Memento"></a><span class="code-item" id=2088>Memento</span> (cont. 3).

## <a name="Memento"></a><span class="code-item" id=2088>Memento</span> (cont. 3)

<a name="Memento.update"></a><span class="ts" id=2100 data-target="#details-2100" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">update</span><span>(</span><span class="ident">key</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">value</span><span>: </span><span class="type-intrinsic">any</span><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-2100">
<div class="comment"><p>Store a value. The value must be JSON-stringifyable.</p>
<p><em>Note</em> that using <code>undefined</code> as value removes the key from the underlying
storage.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">key</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>A string.</p>
</div></td></tr>
<tr><td><span class="ident">value</span><span>: </span><span class="type-intrinsic">any</span></td><td><div class="comment"><p>A value. MUST not contain cyclic references.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="MessageItem"></a><span class="code-item" id=549>MessageItem</span>

<div class="comment"><p>Represents an action that is shown with an information, warning, or
error message.</p>
<p><em>See also</em></p>
<ul>
<li><a href="#window.showInformationMessage">showInformationMessage</a></li>
<li><a href="#window.showWarningMessage">showWarningMessage</a></li>
<li><a href="#window.showErrorMessage">showErrorMessage</a></li>
</ul>
</div>

#### Properties

<a name="MessageItem.isCloseAffordance"></a><span class="ts" id=551 data-target="#details-551" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">isCloseAffordance</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-551">
<div class="comment"><p>A hint for modal dialogs that the item should be triggered
when the user cancels the dialog (e.g. by pressing the ESC
key).</p>
<p>Note: this option is ignored for non-modal messages.</p>
</div>
</div>

<a name="MessageItem.title"></a><span class="ts" id=550 data-target="#details-550" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">title</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-550">
<div class="comment"><p>A short title like &#39;Retry&#39;, &#39;Open Log&#39; etc.</p>
</div>
</div>
