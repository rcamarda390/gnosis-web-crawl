---
title: "VS Code API: <a name=\"GlobalEnvironmentVariableCollection\"></a><span class=\"code-item\" id=3139>GlobalEnvironmentVariable"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"GlobalEnvironmentVariableCollection\"></a><span class=\"code-item\" id=3139>GlobalEnvironmentVariable."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-332.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-334.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="GlobalEnvironmentVariableCollection"></a><span class="code-item" id=3139>GlobalEnvironmentVariable.

## <a name="GlobalEnvironmentVariableCollection"></a><span class="code-item" id=3139>GlobalEnvironmentVariableCollection</span> (cont. 5)

<a name="GlobalEnvironmentVariableCollection.getScoped"></a><span class="ts" id=3141 data-target="#details-3141" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">getScoped</span><span>(</span><span class="ident">scope</span><span>: </span><a class="type-ref" href="#EnvironmentVariableScope">EnvironmentVariableScope</a><span>)</span><span>: </span><a class="type-ref" href="#EnvironmentVariableCollection">EnvironmentVariableCollection</a></span>
<div class="details collapse" id="details-3141">
<div class="comment"><p>Gets scope-specific environment variable collection for the extension. This enables alterations to
terminal environment variables solely within the designated scope, and is applied in addition to (and
after) the global collection.</p>
<p>Each object obtained through this method is isolated and does not impact objects for other scopes,
including the global collection.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">scope</span><span>: </span><a class="type-ref" href="#EnvironmentVariableScope">EnvironmentVariableScope</a></td><td><div class="comment"><p>The scope to which the environment variable collection applies to.</p>
<p>If a scope parameter is omitted, collection applicable to all relevant scopes for that parameter is
returned. For instance, if the &#39;workspaceFolder&#39; parameter is not specified, the collection that applies
across all workspace folders will be returned.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#EnvironmentVariableCollection">EnvironmentVariableCollection</a></td><td><div class="comment"><p>Environment variable collection for the passed in scope.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="GlobalEnvironmentVariableCollection"></a><span class="code-item" id=3139>GlobalEnvironmentVariableCollection</span> (cont. 6)

<a name="GlobalEnvironmentVariableCollection.prepend"></a><span class="ts" id=3156 data-target="#details-3156" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">prepend</span><span>(</span><span class="ident">variable</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">options</span><span>?</span><span>: </span><a class="type-ref" href="#EnvironmentVariableMutatorOptions">EnvironmentVariableMutatorOptions</a><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-3156">
<div class="comment"><p>Prepend a value to an environment variable.</p>
<p>Note that an extension can only make a single change to any one variable, so this will
overwrite any previous calls to replace, append or prepend.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">variable</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The variable to prepend.</p>
</div></td></tr>
<tr><td><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The value to prepend to the variable.</p>
</div></td></tr>
<tr><td><span class="ident">options</span><span>?</span><span>: </span><a class="type-ref" href="#EnvironmentVariableMutatorOptions">EnvironmentVariableMutatorOptions</a></td><td><div class="comment"><p>Options applied to the mutator, when no options are provided this will
default to <code>{ applyAtProcessCreation: true }</code>.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
