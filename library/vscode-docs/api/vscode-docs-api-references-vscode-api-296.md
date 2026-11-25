---
title: "VS Code API: <a name=\"ExtensionKind\"></a><span class=\"code-item\" id=2043>ExtensionKind</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"ExtensionKind\"></a><span class=\"code-item\" id=2043>ExtensionKind</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-295.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-297.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="ExtensionKind"></a><span class="code-item" id=2043>ExtensionKind</span>.

## <a name="ExtensionKind"></a><span class="code-item" id=2043>ExtensionKind</span>

<div class="comment"><p>In a remote window the extension kind describes if an extension
runs where the UI (window) runs or if an extension runs remotely.</p>
</div>

#### Enumeration Members

<a name="ExtensionKind.UI"></a><span class="ts" id=2044 data-target="#details-2044" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">UI</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-2044">
<div class="comment"><p>Extension runs where the UI runs.</p>
</div>
</div>

<a name="ExtensionKind.Workspace"></a><span class="ts" id=2045 data-target="#details-2045" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Workspace</span><span>: </span><span class="type-literal">2</span></span>
<div class="details collapse" id="details-2045">
<div class="comment"><p>Extension runs where the remote extension host runs.</p>
</div>
</div>

## <a name="ExtensionMode"></a><span class="code-item" id=2057>ExtensionMode</span>

<div class="comment"><p>The ExtensionMode is provided on the <code>ExtensionContext</code> and indicates the
mode the specific extension is running in.</p>
</div>

#### Enumeration Members

<a name="ExtensionMode.Production"></a><span class="ts" id=2058 data-target="#details-2058" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Production</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-2058">
<div class="comment"><p>The extension is installed normally (for example, from the marketplace
or VSIX) in the editor.</p>
</div>
</div>

<a name="ExtensionMode.Development"></a><span class="ts" id=2059 data-target="#details-2059" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Development</span><span>: </span><span class="type-literal">2</span></span>
<div class="details collapse" id="details-2059">
<div class="comment"><p>The extension is running from an <code>--extensionDevelopmentPath</code> provided
when launching the editor.</p>
</div>
</div>

<a name="ExtensionMode.Test"></a><span class="ts" id=2060 data-target="#details-2060" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Test</span><span>: </span><span class="type-literal">3</span></span>
<div class="details collapse" id="details-2060">
<div class="comment"><p>The extension is running from an <code>--extensionTestsPath</code> and
the extension host is running unit tests.</p>
</div>
</div>
