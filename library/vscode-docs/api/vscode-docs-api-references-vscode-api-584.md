---
title: "VS Code API: <a name=\"TerminalShellExecution\"></a><span class=\"code-item\" id=1972>TerminalShellExecution</span> (cont. 5"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TerminalShellExecution\"></a><span class=\"code-item\" id=1972>TerminalShellExecution</span> (cont. 5."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-583.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-585.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TerminalShellExecution"></a><span class="code-item" id=1972>TerminalShellExecution</span> (cont. 5.

## <a name="TerminalShellExecution"></a><span class="code-item" id=1972>TerminalShellExecution</span> (cont. 5)

<span class="line"><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">    `  Trusted: </span><span style="--shiki-dark:#569CD6;--shiki-light:#0000FF">${</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">command</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000FF">.</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">commandLine</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000FF">.</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">isTrusted</span><span style="--shiki-dark:#569CD6;--shiki-light:#0000FF">}</span></span>
<span class="line"><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">  ].join('</span><span style="--shiki-dark:#D7BA7D;--shiki-light:#EE0000">\n</span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">');</span></span>
<span class="line"><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">}</span></span></code></pre>
</div>
</div>

<a name="TerminalShellExecution.cwd"></a><span class="ts" id=1974 data-target="#details-1974" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">cwd</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></span>
<div class="details collapse" id="details-1974">
<div class="comment"><p>The working directory that was reported by the shell when this command executed. This
<a href="#Uri">Uri</a> may represent a file on another machine (eg. ssh into another machine). This
requires the shell integration to support working directory reporting.</p>
</div>
</div>

#### Methods

## <a name="TerminalShellExecution"></a><span class="code-item" id=1972>TerminalShellExecution</span> (cont. 6)

<a name="TerminalShellExecution.read"></a><span class="ts" id=1976 data-target="#details-1976" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">read</span><span>(</span><span>)</span><span>: </span><span class="type-ref-ts">AsyncIterable</span>&lt;<span class="type-intrinsic">string</span>&gt;</span>
<div class="details collapse" id="details-1976">
<div class="comment"><p>Creates a stream of raw data (including escape sequences) that is written to the
terminal. This will only include data that was written after <code>read</code> was called for
the first time, ie. you must call <code>read</code> immediately after the command is executed via
<a href="#TerminalShellIntegration.executeCommand">TerminalShellIntegration.executeCommand</a> or
<a href="#window.onDidStartTerminalShellExecution">window.onDidStartTerminalShellExecution</a> to not miss any data.</p>
<p><strong>Example</strong></p>
<pre class="shiki" data-lang="ts" shiki-themes dark-plus light-plus" style="--shiki-dark:#D4D4D4;--shiki-light:#000000;--shiki-dark-bg:#1E1E1E;--shiki-light-bg:#FFFFFF" tabindex="0"><code><span class="line"><span style="--shiki-dark:#6A9955;--shiki-light:#008000">// Log all data written to the terminal for a command</span></span>
