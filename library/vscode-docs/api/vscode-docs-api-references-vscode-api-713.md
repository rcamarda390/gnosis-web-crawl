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
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-712.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-714.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="WorkspaceConfiguration"></a><span class="code-item" id=1701>WorkspaceConfiguration</span> (cont. 1.

## <a name="WorkspaceConfiguration"></a><span class="code-item" id=1701>WorkspaceConfiguration</span> (cont. 10)

<a name="WorkspaceConfiguration.update"></a><span class="ts" id=1729 data-target="#details-1729" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">update</span><span>(</span><span class="ident">section</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">value</span><span>: </span><span class="type-intrinsic">any</span>, <span class="ident">configurationTarget</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span> &#124; <a class="type-ref" href="#ConfigurationTarget">ConfigurationTarget</a>, <span class="ident">overrideInLanguage</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-1729">
<div class="comment"><p>Update a configuration value. The updated configuration values are persisted.</p>
<p>A value can be changed in</p>
<ul>
<li><a href="#ConfigurationTarget.Global">Global settings</a>: Changes the value for all instances of the editor.</li>
<li><a href="#ConfigurationTarget.Workspace">Workspace settings</a>: Changes the value for current workspace, if available.</li>
<li><a href="#ConfigurationTarget.WorkspaceFolder">Workspace folder settings</a>: Changes the value for settings from one of the <a href="#workspace.workspaceFolders">Workspace Folders</a> under which the requested resource belongs to.</li>
<li>Language settings: Changes the value for the requested languageId.</li>
</ul>
<p><em>Note:</em> To remove a configuration value use <code>undefined</code>, like so: <code>config.update(&#39;somekey&#39;, undefined)</code></p>
<ul>
<li><em>throws</em> - error while updating<ul>
<li>configuration which is not registered.</li>
<li>window configuration to workspace folder</li>
<li>configuration to workspace or workspace folder when no workspace is opened.</li>
