---
title: "VS Code API: <a name=\"TerminalShellExecutionEndEvent\"></a><span class=\"code-item\" id=1992>TerminalShellExecutionEndEvent"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TerminalShellExecutionEndEvent\"></a><span class=\"code-item\" id=1992>TerminalShellExecutionEndEvent."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-588.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-590.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TerminalShellExecutionEndEvent"></a><span class="code-item" id=1992>TerminalShellExecutionEndEvent.

## <a name="TerminalShellExecutionEndEvent"></a><span class="code-item" id=1992>TerminalShellExecutionEndEvent</span> (cont. 4)

<span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">      console</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26">log</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">(</span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">'Command succeeded'</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">);</span></span>
<span class="line"><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">    } </span><span style="--shiki-dark:#C586C0;--shiki-light:#AF00DB">else</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> {</span></span>
<span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">      console</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26">log</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">(</span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">'Command failed'</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">);</span></span>
<span class="line"><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">    }</span></span>
<span class="line"><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">  }</span></span>
<span class="line"><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">});</span></span>
<span class="line"></span></code></pre>
</div>
</div>

<a name="TerminalShellExecutionEndEvent.shellIntegration"></a><span class="ts" id=1994 data-target="#details-1994" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">shellIntegration</span><span>: </span><a class="type-ref" href="#TerminalShellIntegration">TerminalShellIntegration</a></span>
<div class="details collapse" id="details-1994">
<div class="comment"><p>The shell integration object.</p>
</div>
</div>

## <a name="TerminalShellExecutionEndEvent"></a><span class="code-item" id=1992>TerminalShellExecutionEndEvent</span> (cont. 5)

<a name="TerminalShellExecutionEndEvent.terminal"></a><span class="ts" id=1993 data-target="#details-1993" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">terminal</span><span>: </span><a class="type-ref" href="#Terminal">Terminal</a></span>
<div class="details collapse" id="details-1993">
<div class="comment"><p>The terminal that shell integration has been activated in.</p>
</div>
</div>
