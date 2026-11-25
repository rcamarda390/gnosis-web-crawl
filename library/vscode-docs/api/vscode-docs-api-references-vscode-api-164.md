---
title: "VS Code API: <a name=\"CodeAction\"></a><span class=\"code-item\" id=622>CodeAction</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"CodeAction\"></a><span class=\"code-item\" id=622>CodeAction</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-163.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-165.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="CodeAction"></a><span class="code-item" id=622>CodeAction</span> (cont. 1).

## <a name="CodeAction"></a><span class="code-item" id=622>CodeAction</span> (cont. 1)

<a name="CodeAction.command"></a><span class="ts" id=630 data-target="#details-630" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">command</span><span>?</span><span>: </span><a class="type-ref" href="#Command">Command</a></span>
<div class="details collapse" id="details-630">
<div class="comment"><p>A <a href="#Command">Command</a> this code action executes.</p>
<p>If this command throws an exception, the editor displays the exception message to users in the editor at the
current cursor position.</p>
</div>
</div>

<a name="CodeAction.diagnostics"></a><span class="ts" id=629 data-target="#details-629" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">diagnostics</span><span>?</span><span>: </span><a class="type-ref" href="#Diagnostic">Diagnostic</a>[]</span>
<div class="details collapse" id="details-629">
<div class="comment"><p><a href="#Diagnostic">Diagnostics</a> that this code action resolves.</p>
</div>
</div>

## <a name="CodeAction"></a><span class="code-item" id=622>CodeAction</span> (cont. 2)

<a name="CodeAction.disabled"></a><span class="ts" id=633 data-target="#details-633" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">disabled</span><span>?</span><span>: </span>{reason: <span class="type-intrinsic">string</span>}</span>
<div class="details collapse" id="details-633">
<div class="comment"><p>Marks that the code action cannot currently be applied.</p>
<ul>
<li><p>Disabled code actions are not shown in automatic <a href="https://code.visualstudio.com/docs/editor/editingevolved#_code-action">lightbulb</a>
code action menu.</p>
</li>
<li><p>Disabled actions are shown as faded out in the code action menu when the user request a more specific type
of code action, such as refactorings.</p>
</li>
<li><p>If the user has a <a href="https://code.visualstudio.com/docs/editor/refactoring#_keybindings-for-code-actions">keybinding</a>
that auto applies a code action and only a disabled code actions are returned, the editor will show the user an
error message with <code>reason</code> in the editor.</p>
</li>
</ul>
</div>
<div class="signature variable-declaration-child">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td>reason: <span class="type-intrinsic">string</span></td><td><div class="comment"><p>Human readable description of why the code action is currently disabled.</p>
<p>This is displayed in the code actions UI.</p>
</div></td></tr>
</table>
</div>
</div>

<a name="CodeAction.edit"></a><span class="ts" id=628 data-target="#details-628" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">edit</span><span>?</span><span>: </span><a class="type-ref" href="#WorkspaceEdit">WorkspaceEdit</a></span>
<div class="details collapse" id="details-628">
<div class="comment"><p>A <a href="#WorkspaceEdit">workspace edit</a> this code action performs.</p>
</div>
</div>
