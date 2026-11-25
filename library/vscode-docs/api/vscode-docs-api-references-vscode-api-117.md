---
title: "VS Code API: workspace (cont. 40)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: workspace (cont. 40)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-116.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-118.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: workspace (cont. 40).

## workspace (cont. 40)

<a name="workspace.getConfiguration"></a><span class="ts" id=3460 data-target="#details-3460" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">getConfiguration</span><span>(</span><span class="ident">section</span><span>?</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">scope</span><span>?</span><span>: </span><a class="type-ref" href="#ConfigurationScope">ConfigurationScope</a><span>)</span><span>: </span><a class="type-ref" href="#WorkspaceConfiguration">WorkspaceConfiguration</a></span>
<div class="details collapse" id="details-3460">
<div class="comment"><p>Get a workspace configuration object.</p>
<p>When a section-identifier is provided only that part of the configuration
is returned. Dots in the section-identifier are interpreted as child-access,
like <code>{ myExt: { setting: { doIt: true }}}</code> and <code>getConfiguration(&#39;myExt.setting&#39;).get(&#39;doIt&#39;) === true</code>.</p>
<p>When a scope is provided configuration confined to that scope is returned. Scope can be a resource or a language identifier or both.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">section</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>A dot-separated identifier.</p>
</div></td></tr>
<tr><td><span class="ident">scope</span><span>?</span><span>: </span><a class="type-ref" href="#ConfigurationScope">ConfigurationScope</a></td><td><div class="comment"><p>A scope for which the configuration is asked for.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#WorkspaceConfiguration">WorkspaceConfiguration</a></td><td><div class="comment"><p>The full configuration or a subset.</p>
</div></td></tr>
</table>
</div>
</div>

## workspace (cont. 41)

<a name="workspace.getWorkspaceFolder"></a><span class="ts" id=3388 data-target="#details-3388" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">getWorkspaceFolder</span><span>(</span><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a><span>)</span><span>: </span><a class="type-ref" href="#WorkspaceFolder">WorkspaceFolder</a></span>
<div class="details collapse" id="details-3388">
<div class="comment"><p>Returns the <a href="#WorkspaceFolder">workspace folder</a> that contains a given uri.</p>
<ul>
<li>returns <code>undefined</code> when the given uri doesn&#39;t match any workspace folder</li>
<li>returns the <em>input</em> when the given uri is a workspace folder itself</li>
</ul>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>An uri.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#WorkspaceFolder">WorkspaceFolder</a></td><td><div class="comment"><p>A workspace folder or <code>undefined</code></p>
</div></td></tr>
</table>
</div>
</div>
