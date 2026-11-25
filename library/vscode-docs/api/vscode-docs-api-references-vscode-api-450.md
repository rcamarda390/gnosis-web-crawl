---
title: "VS Code API: <a name=\"OnTypeFormattingEditProvider\"></a><span class=\"code-item\" id=1178>OnTypeFormattingEditProvider</sp"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"OnTypeFormattingEditProvider\"></a><span class=\"code-item\" id=1178>OnTypeFormattingEditProvider</sp."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-449.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-451.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="OnTypeFormattingEditProvider"></a><span class="code-item" id=1178>OnTypeFormattingEditProvider</sp.

## <a name="OnTypeFormattingEditProvider"></a><span class="code-item" id=1178>OnTypeFormattingEditProvider</span> (cont. 2)

<tr><td><span class="ident">ch</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The character that has been typed.</p>
</div></td></tr>
<tr><td><span class="ident">options</span><span>: </span><a class="type-ref" href="#FormattingOptions">FormattingOptions</a></td><td><div class="comment"><p>Options controlling formatting.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#TextEdit">TextEdit</a>[]&gt;</td><td><div class="comment"><p>A set of text edits or a thenable that resolves to such. The lack of a result can be
signaled by returning <code>undefined</code>, <code>null</code>, or an empty array.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="OpenDialogOptions"></a><span class="code-item" id=530>OpenDialogOptions</span>

<div class="comment"><p>Options to configure the behavior of a file open dialog.</p>
<ul>
<li>Note 1: On Windows and Linux, a file dialog cannot be both a file selector and a folder selector, so if you
set both <code>canSelectFiles</code> and <code>canSelectFolders</code> to <code>true</code> on these platforms, a folder selector will be shown.</li>
<li>Note 2: Explicitly setting <code>canSelectFiles</code> and <code>canSelectFolders</code> to <code>false</code> is futile
and the editor then silently adjusts the options to select files.</li>
</ul>
</div>

#### Properties

<a name="OpenDialogOptions.canSelectFiles"></a><span class="ts" id=533 data-target="#details-533" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">canSelectFiles</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-533">
<div class="comment"><p>Allow to select files, defaults to <code>true</code>.</p>
</div>
</div>

<a name="OpenDialogOptions.canSelectFolders"></a><span class="ts" id=534 data-target="#details-534" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">canSelectFolders</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-534">
<div class="comment"><p>Allow to select folders, defaults to <code>false</code>.</p>
</div>
</div>

<a name="OpenDialogOptions.canSelectMany"></a><span class="ts" id=535 data-target="#details-535" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">canSelectMany</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-535">
<div class="comment"><p>Allow to select many files or folders.</p>
</div>
</div>

## <a name="OpenDialogOptions"></a><span class="code-item" id=530>OpenDialogOptions</span> (cont. 1)

<a name="OpenDialogOptions.defaultUri"></a><span class="ts" id=531 data-target="#details-531" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">defaultUri</span><span>?</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></span>
<div class="details collapse" id="details-531">
<div class="comment"><p>The resource the dialog shows when opened.</p>
</div>
</div>
