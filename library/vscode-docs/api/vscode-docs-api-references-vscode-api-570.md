---
title: "VS Code API: <a name=\"Terminal\"></a><span class=\"code-item\" id=1935>Terminal</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"Terminal\"></a><span class=\"code-item\" id=1935>Terminal</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-569.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-571.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="Terminal"></a><span class="code-item" id=1935>Terminal</span>.

## <a name="Terminal"></a><span class="code-item" id=1935>Terminal</span>

<div class="comment"><p>An individual terminal instance within the integrated terminal.</p>
</div>

#### Properties

<a name="Terminal.creationOptions"></a><span class="ts" id=1938 data-target="#details-1938" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">creationOptions</span><span>: </span><span class="type-ref-ts">Readonly</span>&lt;<a class="type-ref" href="#TerminalOptions">TerminalOptions</a> &#124; <a class="type-ref" href="#ExtensionTerminalOptions">ExtensionTerminalOptions</a>&gt;</span>
<div class="details collapse" id="details-1938">
<div class="comment"><p>The object used to initialize the terminal, this is useful for example to detecting the
shell type of when the terminal was not launched by this extension or for detecting what
folder the shell was launched in.</p>
</div>
</div>

## <a name="Terminal"></a><span class="code-item" id=1935>Terminal</span> (cont. 1)

<a name="Terminal.exitStatus"></a><span class="ts" id=1939 data-target="#details-1939" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">exitStatus</span><span>: </span><a class="type-ref" href="#TerminalExitStatus">TerminalExitStatus</a></span>
<div class="details collapse" id="details-1939">
<div class="comment"><p>The exit status of the terminal, this will be undefined while the terminal is active.</p>
<p><strong>Example:</strong> Show a notification with the exit code when the terminal exits with a
non-zero exit code.</p>
<pre class="shiki" data-lang="typescript" shiki-themes dark-plus light-plus" style="--shiki-dark:#D4D4D4;--shiki-light:#000000;--shiki-dark-bg:#1E1E1E;--shiki-light-bg:#FFFFFF" tabindex="0"><code><span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">window</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26">onDidCloseTerminal</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">(</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">t</span><span style="--shiki-dark:#569CD6;--shiki-light:#0000FF"> =></span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> {</span></span>
