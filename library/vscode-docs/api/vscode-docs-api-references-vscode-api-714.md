---
title: "VS Code API: <a name=\"WorkspaceConfiguration\"></a><span class=\"code-item\" id=1701>WorkspaceConfiguration</span> (cont. 1"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"WorkspaceConfiguration\"></a><span class=\"code-item\" id=1701>WorkspaceConfiguration</span> (cont. 1."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-713.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-715.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="WorkspaceConfiguration"></a><span class="code-item" id=1701>WorkspaceConfiguration</span> (cont. 1.

## <a name="WorkspaceConfiguration"></a><span class="code-item" id=1701>WorkspaceConfiguration</span> (cont. 11)

<li>configuration to workspace folder when there is no workspace folder settings.</li>
<li>configuration to workspace folder when <a href="#WorkspaceConfiguration">WorkspaceConfiguration</a> is not scoped to a resource.</li>
</ul>
</li>
</ul>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">section</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>Configuration name, supports <em>dotted</em> names.</p>
</div></td></tr>
<tr><td><span class="ident">value</span><span>: </span><span class="type-intrinsic">any</span></td><td><div class="comment"><p>The new value.</p>
</div></td></tr>
<tr><td><span class="ident">configurationTarget</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span> &#124; <a class="type-ref" href="#ConfigurationTarget">ConfigurationTarget</a></td><td><div class="comment"><p>The <a href="#ConfigurationTarget">configuration target</a> or a boolean value.
    - If <code>true</code> updates <a href="#ConfigurationTarget.Global">Global settings</a>.
    - If <code>false</code> updates <a href="#ConfigurationTarget.Workspace">Workspace settings</a>.
    - If <code>undefined</code> or <code>null</code> updates to <a href="#ConfigurationTarget.WorkspaceFolder">Workspace folder settings</a> if configuration is resource specific,
    otherwise to <a href="#ConfigurationTarget.Workspace">Workspace settings</a>.</p>
</div></td></tr>
<tr><td><span class="ident">overrideInLanguage</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></td><td><div class="comment"><p>Whether to update the value in the scope of requested languageId or not.
    - If <code>true</code> updates the value under the requested languageId.
    - If <code>undefined</code> updates the value under the requested languageId only if the configuration is defined for the language.</p>

## <a name="WorkspaceConfiguration"></a><span class="code-item" id=1701>WorkspaceConfiguration</span> (cont. 12)

</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="WorkspaceEdit"></a><span class="code-item" id=976>WorkspaceEdit</span>

<div class="comment"><p>A workspace edit is a collection of textual and files changes for
multiple resources and documents.</p>
<p>Use the <a href="#workspace.applyEdit">applyEdit</a>-function to apply a workspace edit.</p>
</div>

#### Constructors

<a name="WorkspaceEdit.WorkspaceEdit"></a><span class="ts" id=978 data-target="#details-978" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">WorkspaceEdit</span><span>(</span><span>)</span><span>: </span><a class="type-ref" href="#WorkspaceEdit">WorkspaceEdit</a></span>
<div class="details collapse" id="details-978">
<div class="comment"></div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#WorkspaceEdit">WorkspaceEdit</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="WorkspaceEdit.size"></a><span class="ts" id=979 data-target="#details-979" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">size</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-979">
<div class="comment"><p>The number of affected resources of textual or resource changes.</p>
</div>
</div>

#### Methods
