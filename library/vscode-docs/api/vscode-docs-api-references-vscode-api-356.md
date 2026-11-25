---
title: "VS Code API: <a name=\"InputBox\"></a><span class=\"code-item\" id=3235>InputBox</span> (cont. 6)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"InputBox\"></a><span class=\"code-item\" id=3235>InputBox</span> (cont. 6)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-355.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-357.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="InputBox"></a><span class="code-item" id=3235>InputBox</span> (cont. 6).

## <a name="InputBox"></a><span class="code-item" id=3235>InputBox</span> (cont. 6)

<a name="InputBox.hide"></a><span class="ts" id=3255 data-target="#details-3255" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">hide</span><span>(</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-3255">
<div class="comment"><p>Hides this input UI.</p>
<p>This will also fire an <a href="#QuickInput.onDidHide">onDidHide</a> event.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

<a name="InputBox.show"></a><span class="ts" id=3253 data-target="#details-3253" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">show</span><span>(</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-3253">
<div class="comment"><p>Makes the input UI visible in its current configuration.</p>
<p>Any other input UI will first fire an <a href="#QuickInput.onDidHide">onDidHide</a> event.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="InputBoxOptions"></a><span class="code-item" id=562>InputBoxOptions</span>

<div class="comment"><p>Options to configure the behavior of the input box UI.</p>
</div>

#### Properties

<a name="InputBoxOptions.ignoreFocusOut"></a><span class="ts" id=569 data-target="#details-569" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">ignoreFocusOut</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-569">
<div class="comment"><p>Set to <code>true</code> to keep the input box open when focus moves to another part of the editor or to another window.
This setting is ignored on iPad and is always false.</p>
</div>
</div>

<a name="InputBoxOptions.password"></a><span class="ts" id=568 data-target="#details-568" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">password</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-568">
<div class="comment"><p>Controls if a password input is shown. Password input hides the typed text.</p>
</div>
</div>

<a name="InputBoxOptions.placeHolder"></a><span class="ts" id=567 data-target="#details-567" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">placeHolder</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-567">
<div class="comment"><p>An optional string to show as placeholder in the input box to guide the user what to type.</p>
</div>
</div>

<a name="InputBoxOptions.prompt"></a><span class="ts" id=566 data-target="#details-566" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">prompt</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-566">
<div class="comment"><p>The text to display underneath the input box.</p>
</div>
</div>
