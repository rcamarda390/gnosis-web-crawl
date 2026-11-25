---
title: "VS Code API: <a name=\"WorkspaceConfiguration\"></a><span class=\"code-item\" id=1701>WorkspaceConfiguration</span> (cont. 7"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"WorkspaceConfiguration\"></a><span class=\"code-item\" id=1701>WorkspaceConfiguration</span> (cont. 7."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-711.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-713.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="WorkspaceConfiguration"></a><span class="code-item" id=1701>WorkspaceConfiguration</span> (cont. 7.

## <a name="WorkspaceConfiguration"></a><span class="code-item" id=1701>WorkspaceConfiguration</span> (cont. 7)

<a name="WorkspaceConfiguration.has"></a><span class="ts" id=1711 data-target="#details-1711" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">has</span><span>(</span><span class="ident">section</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-1711">
<div class="comment"><p>Check if this configuration has a certain value.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">section</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>Configuration name, supports <em>dotted</em> names.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">boolean</span></td><td><div class="comment"><p><code>true</code> if the section doesn&#39;t resolve to <code>undefined</code>.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="WorkspaceConfiguration"></a><span class="code-item" id=1701>WorkspaceConfiguration</span> (cont. 8)

<a name="WorkspaceConfiguration.inspect"></a><span class="ts" id=1714 data-target="#details-1714" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">inspect</span><span>&lt;</span>T<span>&gt;</span><span>(</span><span class="ident">section</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span>{defaultLanguageValue: <span class="type-ref">T</span>, defaultValue: <span class="type-ref">T</span>, globalLanguageValue: <span class="type-ref">T</span>, globalValue: <span class="type-ref">T</span>, key: <span class="type-intrinsic">string</span>, languageIds: <span class="type-intrinsic">string</span>[], workspaceFolderLanguageValue: <span class="type-ref">T</span>, workspaceFolderValue: <span class="type-ref">T</span>, workspaceLanguageValue: <span class="type-ref">T</span>, workspaceValue: <span class="type-ref">T</span>}</span>
<div class="details collapse" id="details-1714">
<div class="comment"><p>Retrieve all information about a configuration setting. A configuration value
often consists of a <em>default</em> value, a global or installation-wide value,
a workspace-specific value, folder-specific value
and language-specific values (if <a href="#WorkspaceConfiguration">WorkspaceConfiguration</a> is scoped to a language).</p>
<p>Also provides all language ids under which the given configuration setting is defined.</p>
<p><em>Note:</em> The configuration name must denote a leaf in the configuration tree
(<code>editor.fontSize</code> vs <code>editor</code>) otherwise no result is returned.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">section</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>Configuration name, supports <em>dotted</em> names.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>

## <a name="WorkspaceConfiguration"></a><span class="code-item" id=1701>WorkspaceConfiguration</span> (cont. 9)

<tr><td>{defaultLanguageValue: <span class="type-ref">T</span>, defaultValue: <span class="type-ref">T</span>, globalLanguageValue: <span class="type-ref">T</span>, globalValue: <span class="type-ref">T</span>, key: <span class="type-intrinsic">string</span>, languageIds: <span class="type-intrinsic">string</span>[], workspaceFolderLanguageValue: <span class="type-ref">T</span>, workspaceFolderValue: <span class="type-ref">T</span>, workspaceLanguageValue: <span class="type-ref">T</span>, workspaceValue: <span class="type-ref">T</span>}</td><td><div class="comment"><p>Information about a configuration setting or <code>undefined</code>.</p>
</div></td></tr>
</table>
</div>
</div>
