---
title: "VS Code API: <a name=\"ConfigurationScope\"></a><span class=\"code-item\" id=3539>ConfigurationScope</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"ConfigurationScope\"></a><span class=\"code-item\" id=3539>ConfigurationScope</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-198.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-200.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="ConfigurationScope"></a><span class="code-item" id=3539>ConfigurationScope</span>.

## <a name="ConfigurationScope"></a><span class="code-item" id=3539>ConfigurationScope</span>

<div class="comment"><p>The configuration scope which can be:</p>
<ul>
<li>a <a href="#Uri">Uri</a> representing a resource</li>
<li>a <a href="#TextDocument">TextDocument</a> representing an open text document</li>
<li>a <a href="#WorkspaceFolder">WorkspaceFolder</a> representing a workspace folder</li>
<li>an object containing:<ul>
<li><code>uri</code>: an optional <a href="#Uri">Uri</a> of a text document</li>
<li><code>languageId</code>: the language identifier of a text document</li>
</ul>
</li>
</ul>
</div>

<a name="ConfigurationScope"></a><span class="ts" id=3539 data-target="#details-3539" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">ConfigurationScope</span><span>: </span><a class="type-ref" href="#Uri">Uri</a> &#124; <a class="type-ref" href="#TextDocument">TextDocument</a> &#124; <a class="type-ref" href="#WorkspaceFolder">WorkspaceFolder</a> &#124; {languageId: <span class="type-intrinsic">string</span>, uri: <a class="type-ref" href="#Uri">Uri</a>}</span>

## <a name="ConfigurationTarget"></a><span class="code-item" id=1697>ConfigurationTarget</span>

<div class="comment"><p>The configuration target</p>
</div>

#### Enumeration Members

<a name="ConfigurationTarget.Global"></a><span class="ts" id=1698 data-target="#details-1698" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Global</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-1698">
<div class="comment"><p>Global configuration</p>
</div>
</div>

<a name="ConfigurationTarget.Workspace"></a><span class="ts" id=1699 data-target="#details-1699" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Workspace</span><span>: </span><span class="type-literal">2</span></span>
<div class="details collapse" id="details-1699">
<div class="comment"><p>Workspace configuration</p>
</div>
</div>

<a name="ConfigurationTarget.WorkspaceFolder"></a><span class="ts" id=1700 data-target="#details-1700" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">WorkspaceFolder</span><span>: </span><span class="type-literal">3</span></span>
<div class="details collapse" id="details-1700">
<div class="comment"><p>Workspace folder configuration</p>
</div>
</div>
