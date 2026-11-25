---
title: "VS Code API: <a name=\"Pseudoterminal\"></a><span class=\"code-item\" id=3065>Pseudoterminal</span> (cont. 16)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"Pseudoterminal\"></a><span class=\"code-item\" id=3065>Pseudoterminal</span> (cont. 16)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-474.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-476.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="Pseudoterminal"></a><span class="code-item" id=3065>Pseudoterminal</span> (cont. 16).

## <a name="Pseudoterminal"></a><span class="code-item" id=3065>Pseudoterminal</span> (cont. 16)

<pre class="shiki" data-lang="typescript" shiki-themes dark-plus light-plus" style="--shiki-dark:#D4D4D4;--shiki-light:#000000;--shiki-dark-bg:#1E1E1E;--shiki-light-bg:#FFFFFF" tabindex="0"><code><span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">writeEmitter</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26">fire</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">(</span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">'</span><span style="--shiki-dark:#D7BA7D;--shiki-light:#EE0000">\x1b</span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">[10;20H*'</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">);</span></span>
<span class="line"></span></code></pre>
</div>
</div>

#### Methods

<a name="Pseudoterminal.close"></a><span class="ts" id=3074 data-target="#details-3074" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">close</span><span>(</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-3074">
<div class="comment"><p>Implement to handle when the terminal is closed by an act of the user.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="Pseudoterminal"></a><span class="code-item" id=3065>Pseudoterminal</span> (cont. 17)

<a name="Pseudoterminal.handleInput"></a><span class="ts" id=3076 data-target="#details-3076" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">handleInput</span><span>(</span><span class="ident">data</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-3076">
<div class="comment"><p>Implement to handle incoming keystrokes in the terminal or when an extension calls
<a href="#Terminal.sendText">Terminal.sendText</a>. <code>data</code> contains the keystrokes/text serialized into
their corresponding VT sequence representation.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">data</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The incoming data.</p>
<p><strong>Example:</strong> Echo input in the terminal. The sequence for enter (<code>\r</code>) is translated to
CRLF to go to a new line and move the cursor to the start of the line.</p>
