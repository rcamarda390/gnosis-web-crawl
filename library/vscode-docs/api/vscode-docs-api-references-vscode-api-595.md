---
title: "VS Code API: <a name=\"TerminalShellIntegration\"></a><span class=\"code-item\" id=1964>TerminalShellIntegration</span> (con"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TerminalShellIntegration\"></a><span class=\"code-item\" id=1964>TerminalShellIntegration</span> (con."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-594.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-596.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TerminalShellIntegration"></a><span class="code-item" id=1964>TerminalShellIntegration</span> (con.

## <a name="TerminalShellIntegration"></a><span class="code-item" id=1964>TerminalShellIntegration</span> (cont. 9)

<a name="TerminalShellIntegration.executeCommand"></a><span class="ts" id=1969 data-target="#details-1969" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">executeCommand</span><span>(</span><span class="ident">executable</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">args</span><span>: </span><span class="type-intrinsic">string</span>[]<span>)</span><span>: </span><a class="type-ref" href="#TerminalShellExecution">TerminalShellExecution</a></span>
<div class="details collapse" id="details-1969">
<div class="comment"><p>Execute a command, sending ^C as necessary to interrupt any running command if needed.</p>
<p><em>Note</em> This is not guaranteed to work as <a href="https://code.visualstudio.com/docs/terminal/shell-integration">shell integration</a>
must be activated. Check whether <a href="#TerminalShellExecution.exitCode">TerminalShellExecution.exitCode</a> is rejected to
verify whether it was successful.</p>
<p><strong>Example</strong></p>
<pre class="shiki" data-lang="ts" shiki-themes dark-plus light-plus" style="--shiki-dark:#D4D4D4;--shiki-light:#000000;--shiki-dark-bg:#1E1E1E;--shiki-light-bg:#FFFFFF" tabindex="0"><code><span class="line"><span style="--shiki-dark:#6A9955;--shiki-light:#008000">// Execute a command in a terminal immediately after being created</span></span>
<span class="line"><span style="--shiki-dark:#569CD6;--shiki-light:#0000FF">const</span><span style="--shiki-dark:#4FC1FF;--shiki-light:#0070C1"> myTerm</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> = </span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">window</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26">createTerminal</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">();</span></span>

## <a name="TerminalShellIntegration"></a><span class="code-item" id=1964>TerminalShellIntegration</span> (cont. 10)

<span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">window</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26">onDidChangeTerminalShellIntegration</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">(</span><span style="--shiki-dark:#569CD6;--shiki-light:#0000FF">async</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> ({ </span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">terminal</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">, </span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">shellIntegration</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> }) </span><span style="--shiki-dark:#569CD6;--shiki-light:#0000FF">=></span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> {</span></span>
<span class="line"><span style="--shiki-dark:#C586C0;--shiki-light:#AF00DB">  if</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> (</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">terminal</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> === </span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">myTerm</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">) {</span></span>
<span class="line"><span style="--shiki-dark:#569CD6;--shiki-light:#0000FF">    const</span><span style="--shiki-dark:#4FC1FF;--shiki-light:#0070C1"> command</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> = </span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">shellIntegration</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26">executeCommand</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">({</span></span>
