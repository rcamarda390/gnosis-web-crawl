---
title: "VS Code API: <a name=\"TerminalOptions\"></a><span class=\"code-item\" id=3040>TerminalOptions</span> (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TerminalOptions\"></a><span class=\"code-item\" id=3040>TerminalOptions</span> (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-578.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-580.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TerminalOptions"></a><span class="code-item" id=3040>TerminalOptions</span> (cont. 2).

## <a name="TerminalOptions"></a><span class="code-item" id=3040>TerminalOptions</span> (cont. 2)

<a name="TerminalOptions.location"></a><span class="ts" id=3054 data-target="#details-3054" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">location</span><span>?</span><span>: </span><a class="type-ref" href="#TerminalEditorLocationOptions">TerminalEditorLocationOptions</a> &#124; <a class="type-ref" href="#TerminalSplitLocationOptions">TerminalSplitLocationOptions</a> &#124; <a class="type-ref" href="#TerminalLocation">TerminalLocation</a></span>
<div class="details collapse" id="details-3054">
<div class="comment"><p>The <a href="#TerminalLocation">TerminalLocation</a> or <a href="#TerminalEditorLocationOptions">TerminalEditorLocationOptions</a> or <a href="#TerminalSplitLocationOptions">TerminalSplitLocationOptions</a> for the terminal.</p>
</div>
</div>

<a name="TerminalOptions.message"></a><span class="ts" id=3051 data-target="#details-3051" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">message</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-3051">
<div class="comment"><p>A message to write to the terminal on first launch, note that this is not sent to the
process but, rather written directly to the terminal. This supports escape sequences such
a setting text style.</p>
</div>
</div>

<a name="TerminalOptions.name"></a><span class="ts" id=3041 data-target="#details-3041" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">name</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-3041">
<div class="comment"><p>A human-readable string which will be used to represent the terminal in the UI.</p>
</div>
</div>

## <a name="TerminalOptions"></a><span class="code-item" id=3040>TerminalOptions</span> (cont. 3)

<a name="TerminalOptions.shellArgs"></a><span class="ts" id=3043 data-target="#details-3043" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">shellArgs</span><span>?</span><span>: </span><span class="type-intrinsic">string</span> &#124; <span class="type-intrinsic">string</span>[]</span>
<div class="details collapse" id="details-3043">
<div class="comment"><p>Args for the custom shell executable. A string can be used on Windows only which allows
specifying shell args in <a href="https://msdn.microsoft.com/en-au/08dfcab2-eb6e-49a4-80eb-87d4076c98c6">command-line format</a>.</p>
</div>
</div>

<a name="TerminalOptions.shellIntegrationNonce"></a><span class="ts" id=3056 data-target="#details-3056" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">shellIntegrationNonce</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-3056">
<div class="comment"><p>The nonce to use to verify shell integration sequences are coming from a trusted source.
An example impact of UX of this is if the command line is reported with a nonce, it will
not need to verify with the user that the command line is correct before rerunning it
via the <a href="https://code.visualstudio.com/docs/terminal/shell-integration#_command-decorations-and-the-overview-ruler">shell integration command decoration</a>.</p>
<p>This should be used if the terminal includes <a href="https://code.visualstudio.com/docs/terminal/shell-integration#_supported-escape-sequences">custom shell integration support</a>.
It should be set to a random GUID which will then set the <code>VSCODE_NONCE</code> environment
variable. Inside the shell, this should then be removed from the environment so as to
protect it from general access. Once that is done it can be passed through in the
relevant sequences to make them trusted.</p>
</div>
</div>
