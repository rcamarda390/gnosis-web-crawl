---
title: "VS Code API: workspace (cont. 62)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: workspace (cont. 62)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-127.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-129.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: workspace (cont. 62).

## workspace (cont. 62)

<p><strong>Note:</strong> it is not valid to call <a href="#workspace.updateWorkspaceFolders">updateWorkspaceFolders()</a> multiple times
without waiting for the <a href="#workspace.onDidChangeWorkspaceFolders">onDidChangeWorkspaceFolders()</a> to fire.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">start</span><span>: </span><span class="type-intrinsic">number</span></td><td><div class="comment"><p>the zero-based location in the list of currently opened <a href="#WorkspaceFolder">workspace folders</a>
from which to start deleting workspace folders.</p>
</div></td></tr>
<tr><td><span class="ident">deleteCount</span><span>: </span><span class="type-intrinsic">number</span></td><td><div class="comment"><p>the optional number of workspace folders to remove.</p>
</div></td></tr>
<tr><td><span>...</span><span class="ident">workspaceFoldersToAdd</span><span>: </span>Array&lt;{name: <span class="type-intrinsic">string</span>, uri: <a class="type-ref" href="#Uri">Uri</a>}&gt;</td><td><div class="comment"><p>the optional variable set of workspace folders to add in place of the deleted ones.
Each workspace is identified with a mandatory URI and an optional name.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">boolean</span></td><td><div class="comment"><p>true if the operation was successfully started and false otherwise if arguments were used that would result
in invalid workspace folder state (e.g. 2 folders with the same URI).</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="AccessibilityInformation"></a><span class="code-item" id=1907>AccessibilityInformation</span>

<div class="comment"><p>Accessibility information which controls screen reader behavior.</p>
</div>

#### Properties

<a name="AccessibilityInformation.label"></a><span class="ts" id=1908 data-target="#details-1908" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-1908">
<div class="comment"><p>Label to be read out by a screen reader once the item has focus.</p>
</div>
</div>

<a name="AccessibilityInformation.role"></a><span class="ts" id=1909 data-target="#details-1909" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">role</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-1909">
<div class="comment"><p>Role of the widget which defines how a screen reader interacts with it.
The role should be set in special cases when for example a tree-like element behaves like a checkbox.
If role is not specified the editor will pick the appropriate role automatically.
More about aria roles can be found here <a href="https://w3c.github.io/aria/#widget_roles">https://w3c.github.io/aria/#widget_roles</a></p>
</div>
</div>

## <a name="AuthenticationForceNewSessionOptions"></a><span class="code-item" id=4387>AuthenticationForceNewSessionOptions</span>

<div class="comment"><p>Optional options to be used when calling <a href="#authentication.getSession">authentication.getSession</a> with the flag <code>forceNewSession</code>.</p>
<ul>
<li><em>deprecated</em> - Use <a href="#AuthenticationGetSessionPresentationOptions">AuthenticationGetSessionPresentationOptions</a> instead.</li>
</ul>
</div>

<a name="AuthenticationForceNewSessionOptions"></a><span class="ts" id=4387 data-target="#details-4387" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">AuthenticationForceNewSessionOptions</span><span>: </span><a class="type-ref" href="#AuthenticationGetSessionPresentationOptions">AuthenticationGetSessionPresentationOptions</a></span>
