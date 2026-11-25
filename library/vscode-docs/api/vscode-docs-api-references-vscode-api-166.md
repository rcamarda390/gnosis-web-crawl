---
title: "VS Code API: <a name=\"CodeActionKind\"></a><span class=\"code-item\" id=590>CodeActionKind</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"CodeActionKind\"></a><span class=\"code-item\" id=590>CodeActionKind</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-165.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-167.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="CodeActionKind"></a><span class="code-item" id=590>CodeActionKind</span>.

## <a name="CodeActionKind"></a><span class="code-item" id=590>CodeActionKind</span>

<div class="comment"><p>Kind of a code action.</p>
<p>Kinds are a hierarchical list of identifiers separated by <code>.</code>, e.g. <code>&quot;refactor.extract.function&quot;</code>.</p>
<p>Code action kinds are used by the editor for UI elements such as the refactoring context menu. Users
can also trigger code actions with a specific kind with the <code>editor.action.codeAction</code> command.</p>
</div>

#### Static

<a name="CodeActionKind.Empty"></a><span class="ts" id=591 data-target="#details-591" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Empty</span><span>: </span><a class="type-ref" href="#CodeActionKind">CodeActionKind</a></span>
<div class="details collapse" id="details-591">
<div class="comment"><p>Empty kind.</p>
</div>
</div>

## <a name="CodeActionKind"></a><span class="code-item" id=590>CodeActionKind</span> (cont. 1)

<a name="CodeActionKind.Notebook"></a><span class="ts" id=601 data-target="#details-601" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Notebook</span><span>: </span><a class="type-ref" href="#CodeActionKind">CodeActionKind</a></span>
<div class="details collapse" id="details-601">
<div class="comment"><p>Base kind for all code actions applying to the entire notebook&#39;s scope. CodeActionKinds using
this should always begin with <code>notebook.</code></p>
<p>This requires that new CodeActions be created for it and contributed via extensions.
Pre-existing kinds can not just have the new <code>notebook.</code> prefix added to them, as the functionality
is unique to the full-notebook scope.</p>
<p>Notebook CodeActionKinds can be initialized as either of the following (both resulting in <code>notebook.source.xyz</code>):</p>
<ul>
<li><code>const newKind =  CodeActionKind.Notebook.append(CodeActionKind.Source.append(&#39;xyz&#39;).value)</code></li>
<li><code>const newKind =  CodeActionKind.Notebook.append(&#39;source.xyz&#39;)</code></li>
</ul>
<p>Example Kinds/Actions:</p>
<ul>
<li><code>notebook.source.organizeImports</code> (might move all imports to a new top cell)</li>
<li><code>notebook.source.normalizeVariableNames</code> (might rename all variables to a standardized casing format)</li>
</ul>
</div>
</div>

<a name="CodeActionKind.QuickFix"></a><span class="ts" id=592 data-target="#details-592" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">QuickFix</span><span>: </span><a class="type-ref" href="#CodeActionKind">CodeActionKind</a></span>
<div class="details collapse" id="details-592">
<div class="comment"><p>Base kind for quickfix actions: <code>quickfix</code>.</p>
<p>Quick fix actions address a problem in the code and are shown in the normal code action context menu.</p>
</div>
</div>
