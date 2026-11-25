---
title: "VS Code API: <a name=\"EnvironmentVariableCollection\"></a><span class=\"code-item\" id=3104>EnvironmentVariableCollection</"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"EnvironmentVariableCollection\"></a><span class=\"code-item\" id=3104>EnvironmentVariableCollection</."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-283.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-285.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="EnvironmentVariableCollection"></a><span class="code-item" id=3104>EnvironmentVariableCollection</.

## <a name="EnvironmentVariableCollection"></a><span class="code-item" id=3104>EnvironmentVariableCollection</span> (cont. 4)

<a name="EnvironmentVariableCollection.get"></a><span class="ts" id=3123 data-target="#details-3123" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">get</span><span>(</span><span class="ident">variable</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#EnvironmentVariableMutator">EnvironmentVariableMutator</a></span>
<div class="details collapse" id="details-3123">
<div class="comment"><p>Gets the mutator that this collection applies to a variable, if any.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">variable</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The variable to get the mutator for.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#EnvironmentVariableMutator">EnvironmentVariableMutator</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="EnvironmentVariableCollection"></a><span class="code-item" id=3104>EnvironmentVariableCollection</span> (cont. 5)

<a name="EnvironmentVariableCollection.prepend"></a><span class="ts" id=3118 data-target="#details-3118" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">prepend</span><span>(</span><span class="ident">variable</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">options</span><span>?</span><span>: </span><a class="type-ref" href="#EnvironmentVariableMutatorOptions">EnvironmentVariableMutatorOptions</a><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-3118">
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
