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
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-284.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-286.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="EnvironmentVariableCollection"></a><span class="code-item" id=3104>EnvironmentVariableCollection</.

## <a name="EnvironmentVariableCollection"></a><span class="code-item" id=3104>EnvironmentVariableCollection</span> (cont. 6)

<a name="EnvironmentVariableCollection.replace"></a><span class="ts" id=3108 data-target="#details-3108" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">replace</span><span>(</span><span class="ident">variable</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">options</span><span>?</span><span>: </span><a class="type-ref" href="#EnvironmentVariableMutatorOptions">EnvironmentVariableMutatorOptions</a><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-3108">
<div class="comment"><p>Replace an environment variable with a value.</p>
<p>Note that an extension can only make a single change to any one variable, so this will
overwrite any previous calls to replace, append or prepend.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">variable</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The variable to replace.</p>
</div></td></tr>
<tr><td><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The value to replace the variable with.</p>
</div></td></tr>
<tr><td><span class="ident">options</span><span>?</span><span>: </span><a class="type-ref" href="#EnvironmentVariableMutatorOptions">EnvironmentVariableMutatorOptions</a></td><td><div class="comment"><p>Options applied to the mutator, when no options are provided this will
default to <code>{ applyAtProcessCreation: true }</code>.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="EnvironmentVariableMutator"></a><span class="code-item" id=3100>EnvironmentVariableMutator</span>

<div class="comment"><p>A type of mutation and its value to be applied to an environment variable.</p>
</div>

#### Properties

<a name="EnvironmentVariableMutator.options"></a><span class="ts" id=3103 data-target="#details-3103" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">options</span><span>: </span><a class="type-ref" href="#EnvironmentVariableMutatorOptions">EnvironmentVariableMutatorOptions</a></span>
<div class="details collapse" id="details-3103">
<div class="comment"><p>Options applied to the mutator.</p>
</div>
</div>

<a name="EnvironmentVariableMutator.type"></a><span class="ts" id=3101 data-target="#details-3101" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">type</span><span>: </span><a class="type-ref" href="#EnvironmentVariableMutatorType">EnvironmentVariableMutatorType</a></span>
<div class="details collapse" id="details-3101">
<div class="comment"><p>The type of mutation that will occur to the variable.</p>
</div>
</div>

<a name="EnvironmentVariableMutator.value"></a><span class="ts" id=3102 data-target="#details-3102" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-3102">
<div class="comment"><p>The value to use for the variable.</p>
</div>
</div>
