---
title: "VS Code API: <a name=\"Pseudoterminal\"></a><span class=\"code-item\" id=3065>Pseudoterminal</span> (cont. 8)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"Pseudoterminal\"></a><span class=\"code-item\" id=3065>Pseudoterminal</span> (cont. 8)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-470.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-472.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="Pseudoterminal"></a><span class="code-item" id=3065>Pseudoterminal</span> (cont. 8).

## <a name="Pseudoterminal"></a><span class="code-item" id=3065>Pseudoterminal</span> (cont. 8)

<span class="line"><span style="--shiki-dark:#569CD6;--shiki-light:#0000FF">const</span><span style="--shiki-dark:#4FC1FF;--shiki-light:#0070C1"> terminal</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> = </span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">vscode</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">window</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26">createTerminal</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">({ </span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">name:</span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515"> 'Exit example'</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">, </span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">pty</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> });</span></span>
<span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">terminal</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26">show</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">(</span><span style="--shiki-dark:#569CD6;--shiki-light:#0000FF">true</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">);</span></span>
<span class="line"></span></code></pre>
</div>
</div>

## <a name="Pseudoterminal"></a><span class="code-item" id=3065>Pseudoterminal</span> (cont. 9)

<a name="Pseudoterminal.onDidOverrideDimensions"></a><span class="ts" id=3067 data-target="#details-3067" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidOverrideDimensions</span><span>?</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#TerminalDimensions">TerminalDimensions</a>&gt;</span>
<div class="details collapse" id="details-3067">
<div class="comment"><p>An event that when fired allows overriding the <a href="#Pseudoterminal.setDimensions">dimensions</a> of the
terminal. Note that when set, the overridden dimensions will only take effect when they
are lower than the actual dimensions of the terminal (ie. there will never be a scroll
bar). Set to <code>undefined</code> for the terminal to go back to the regular dimensions (fit to
the size of the panel).</p>
<p>Events fired before <a href="#Pseudoterminal.open">Pseudoterminal.open</a> is called will be be ignored.</p>
<p><strong>Example:</strong> Override the dimensions of a terminal to 20 columns and 10 rows</p>
