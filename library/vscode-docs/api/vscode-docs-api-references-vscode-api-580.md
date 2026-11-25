---
title: "VS Code API: <a name=\"TerminalOptions\"></a><span class=\"code-item\" id=3040>TerminalOptions</span> (cont. 4)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TerminalOptions\"></a><span class=\"code-item\" id=3040>TerminalOptions</span> (cont. 4)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-579.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-581.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TerminalOptions"></a><span class="code-item" id=3040>TerminalOptions</span> (cont. 4).

## <a name="TerminalOptions"></a><span class="code-item" id=3040>TerminalOptions</span> (cont. 4)

<a name="TerminalOptions.shellPath"></a><span class="ts" id=3042 data-target="#details-3042" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">shellPath</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-3042">
<div class="comment"><p>A path to a custom shell executable to be used in the terminal.</p>
</div>
</div>

<a name="TerminalOptions.strictEnv"></a><span class="ts" id=3049 data-target="#details-3049" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">strictEnv</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-3049">
<div class="comment"><p>Whether the terminal process environment should be exactly as provided in
<code>TerminalOptions.env</code>. When this is false (default), the environment will be based on the
window&#39;s environment and also apply configured platform settings like
<code>terminal.integrated.env.windows</code> on top. When this is true, the complete environment
must be provided as nothing will be inherited from the process or any configuration.</p>
</div>
</div>

## <a name="TerminalProfile"></a><span class="code-item" id=2022>TerminalProfile</span>

<div class="comment"><p>A terminal profile defines how a terminal will be launched.</p>
</div>

#### Constructors

<a name="TerminalProfile.TerminalProfile"></a><span class="ts" id=2024 data-target="#details-2024" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">TerminalProfile</span><span>(</span><span class="ident">options</span><span>: </span><a class="type-ref" href="#TerminalOptions">TerminalOptions</a> &#124; <a class="type-ref" href="#ExtensionTerminalOptions">ExtensionTerminalOptions</a><span>)</span><span>: </span><a class="type-ref" href="#TerminalProfile">TerminalProfile</a></span>
<div class="details collapse" id="details-2024">
<div class="comment"><p>Creates a new terminal profile.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">options</span><span>: </span><a class="type-ref" href="#TerminalOptions">TerminalOptions</a> &#124; <a class="type-ref" href="#ExtensionTerminalOptions">ExtensionTerminalOptions</a></td><td><div class="comment"><p>The options that the terminal will launch with.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#TerminalProfile">TerminalProfile</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="TerminalProfile.options"></a><span class="ts" id=2026 data-target="#details-2026" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">options</span><span>: </span><a class="type-ref" href="#TerminalOptions">TerminalOptions</a> &#124; <a class="type-ref" href="#ExtensionTerminalOptions">ExtensionTerminalOptions</a></span>
<div class="details collapse" id="details-2026">
<div class="comment"><p>The options that the terminal will launch with.</p>
</div>
</div>
