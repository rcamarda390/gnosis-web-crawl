---
title: "VS Code API: <a name=\"WorkspaceConfiguration\"></a><span class=\"code-item\" id=1701>WorkspaceConfiguration</span> (cont. 5"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"WorkspaceConfiguration\"></a><span class=\"code-item\" id=1701>WorkspaceConfiguration</span> (cont. 5."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-710.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-712.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="WorkspaceConfiguration"></a><span class="code-item" id=1701>WorkspaceConfiguration</span> (cont. 5.

## <a name="WorkspaceConfiguration"></a><span class="code-item" id=1701>WorkspaceConfiguration</span> (cont. 5)

<span class="line"><span style="--shiki-dark:#569CD6;--shiki-light:#0000FF">const</span><span style="--shiki-dark:#4FC1FF;--shiki-light:#0070C1"> values</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> = </span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">config</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26">get</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">(</span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">'configurations'</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">);</span></span>
<span class="line"></span></code></pre>
<p>Refer to <a href="https://code.visualstudio.com/docs/getstarted/settings">Settings</a> for more information.</p>
</div>

#### Methods

<a name="WorkspaceConfiguration.get"></a><span class="ts" id=1703 data-target="#details-1703" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">get</span><span>&lt;</span>T<span>&gt;</span><span>(</span><span class="ident">section</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><span class="type-ref">T</span></span>
<div class="details collapse" id="details-1703">
<div class="comment"><p>Return a value from this configuration.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">section</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>Configuration name, supports <em>dotted</em> names.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">T</span></td><td><div class="comment"><p>The value <code>section</code> denotes or <code>undefined</code>.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="WorkspaceConfiguration"></a><span class="code-item" id=1701>WorkspaceConfiguration</span> (cont. 6)

<a name="WorkspaceConfiguration.get"></a><span class="ts" id=1706 data-target="#details-1706" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">get</span><span>&lt;</span>T<span>&gt;</span><span>(</span><span class="ident">section</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">defaultValue</span><span>: </span><span class="type-ref">T</span><span>)</span><span>: </span><span class="type-ref">T</span></span>
<div class="details collapse" id="details-1706">
<div class="comment"><p>Return a value from this configuration.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">section</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>Configuration name, supports <em>dotted</em> names.</p>
</div></td></tr>
<tr><td><span class="ident">defaultValue</span><span>: </span><span class="type-ref">T</span></td><td><div class="comment"><p>A value should be returned when no value could be found, is <code>undefined</code>.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">T</span></td><td><div class="comment"><p>The value <code>section</code> denotes or the default.</p>
</div></td></tr>
</table>
</div>
</div>
