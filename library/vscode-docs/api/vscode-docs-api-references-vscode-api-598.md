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
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-597.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-599.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TerminalShellIntegration"></a><span class="code-item" id=1964>TerminalShellIntegration</span> (con.

## <a name="TerminalShellIntegration"></a><span class="code-item" id=1964>TerminalShellIntegration</span> (cont. 15)

<span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">  console</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26">log</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">(</span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">Command exited with code </span><span style="--shiki-dark:#569CD6;--shiki-light:#0000FF">${</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">code</span><span style="--shiki-dark:#569CD6;--shiki-light:#0000FF">}</span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515"></span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">);</span></span>
<span class="line"><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">} </span><span style="--shiki-dark:#C586C0;--shiki-light:#AF00DB">else</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> {</span></span>
<span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">  term</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26">sendText</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">(</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">commandLine</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">);</span></span>
<span class="line"><span style="--shiki-dark:#6A9955;--shiki-light:#008000">  // Without shell integration, we can't know when the command has finished or what the</span></span>
<span class="line"><span style="--shiki-dark:#6A9955;--shiki-light:#008000">  // exit code was.</span></span>
<span class="line"><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">}</span></span>
<span class="line"></span></code></pre>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>

## <a name="TerminalShellIntegration"></a><span class="code-item" id=1964>TerminalShellIntegration</span> (cont. 16)

<tr><td><span class="ident">executable</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>A command to run.</p>
</div></td></tr>
<tr><td><span class="ident">args</span><span>: </span><span class="type-intrinsic">string</span>[]</td><td><div class="comment"><p>Arguments to launch the executable with. The arguments will be escaped such
that they are interpreted as single arguments when the argument both contains whitespace
and does not include any single quote, double quote or backtick characters.</p>
<p>Note that this escaping is not intended to be a security measure, be careful when passing
untrusted data to this API as strings like <code>$(...)</code> can often be used in shells to
execute code within a string.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#TerminalShellExecution">TerminalShellExecution</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
