---
title: "VS Code API: window (cont. 16)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: window (cont. 16)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-75.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-77.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: window (cont. 16).

## window (cont. 16)

<a name="window.createTerminal"></a><span class="ts" id=2817 data-target="#details-2817" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">createTerminal</span><span>(</span><span class="ident">name</span><span>?</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">shellPath</span><span>?</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">shellArgs</span><span>?</span><span>: </span><span class="type-intrinsic">string</span> &#124; readonly <span class="type-intrinsic">string</span>[]<span>)</span><span>: </span><a class="type-ref" href="#Terminal">Terminal</a></span>
<div class="details collapse" id="details-2817">
<div class="comment"><p>Creates a <a href="#Terminal">Terminal</a> with a backing shell process. The cwd of the terminal will be the workspace
directory if it exists.</p>
<ul>
<li><em>throws</em> - When running in an environment where a new process cannot be started.</li>
</ul>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">name</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>Optional human-readable string which will be used to represent the terminal in the UI.</p>
</div></td></tr>
<tr><td><span class="ident">shellPath</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>Optional path to a custom shell executable to be used in the terminal.</p>
</div></td></tr>
<tr><td><span class="ident">shellArgs</span><span>?</span><span>: </span><span class="type-intrinsic">string</span> &#124; readonly <span class="type-intrinsic">string</span>[]</td><td><div class="comment"><p>Optional args for the custom shell executable. A string can be used on Windows only which
allows specifying shell args in

## window (cont. 17)

<a href="https://msdn.microsoft.com/en-au/08dfcab2-eb6e-49a4-80eb-87d4076c98c6">command-line format</a>.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Terminal">Terminal</a></td><td><div class="comment"><p>A new Terminal.</p>
</div></td></tr>
</table>
</div>
</div>

<a name="window.createTerminal"></a><span class="ts" id=2821 data-target="#details-2821" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">createTerminal</span><span>(</span><span class="ident">options</span><span>: </span><a class="type-ref" href="#TerminalOptions">TerminalOptions</a><span>)</span><span>: </span><a class="type-ref" href="#Terminal">Terminal</a></span>
<div class="details collapse" id="details-2821">
<div class="comment"><p>Creates a <a href="#Terminal">Terminal</a> with a backing shell process.</p>
<ul>
<li><em>throws</em> - When running in an environment where a new process cannot be started.</li>
</ul>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">options</span><span>: </span><a class="type-ref" href="#TerminalOptions">TerminalOptions</a></td><td><div class="comment"><p>A TerminalOptions object describing the characteristics of the new terminal.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Terminal">Terminal</a></td><td><div class="comment"><p>A new Terminal.</p>
</div></td></tr>
</table>
</div>
</div>
