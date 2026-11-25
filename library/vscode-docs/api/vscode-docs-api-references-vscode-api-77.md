---
title: "VS Code API: window (cont. 18)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: window (cont. 18)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-76.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-78.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: window (cont. 18).

## window (cont. 18)

<a name="window.createTerminal"></a><span class="ts" id=2823 data-target="#details-2823" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">createTerminal</span><span>(</span><span class="ident">options</span><span>: </span><a class="type-ref" href="#ExtensionTerminalOptions">ExtensionTerminalOptions</a><span>)</span><span>: </span><a class="type-ref" href="#Terminal">Terminal</a></span>
<div class="details collapse" id="details-2823">
<div class="comment"><p>Creates a <a href="#Terminal">Terminal</a> where an extension controls its input and output.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">options</span><span>: </span><a class="type-ref" href="#ExtensionTerminalOptions">ExtensionTerminalOptions</a></td><td><div class="comment"><p>An <a href="#ExtensionTerminalOptions">ExtensionTerminalOptions</a> object describing
the characteristics of the new terminal.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Terminal">Terminal</a></td><td><div class="comment"><p>A new Terminal.</p>
</div></td></tr>
</table>
</div>
</div>

## window (cont. 19)

<a name="window.createTextEditorDecorationType"></a><span class="ts" id=2662 data-target="#details-2662" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">createTextEditorDecorationType</span><span>(</span><span class="ident">options</span><span>: </span><a class="type-ref" href="#DecorationRenderOptions">DecorationRenderOptions</a><span>)</span><span>: </span><a class="type-ref" href="#TextEditorDecorationType">TextEditorDecorationType</a></span>
<div class="details collapse" id="details-2662">
<div class="comment"><p>Create a TextEditorDecorationType that can be used to add decorations to text editors.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">options</span><span>: </span><a class="type-ref" href="#DecorationRenderOptions">DecorationRenderOptions</a></td><td><div class="comment"><p>Rendering options for the decoration type.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#TextEditorDecorationType">TextEditorDecorationType</a></td><td><div class="comment"><p>A new decoration type instance.</p>
</div></td></tr>
</table>
</div>
</div>
