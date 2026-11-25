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
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-281.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-283.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="EnvironmentVariableCollection"></a><span class="code-item" id=3104>EnvironmentVariableCollection</.

## <a name="EnvironmentVariableCollection"></a><span class="code-item" id=3104>EnvironmentVariableCollection</span>

<div class="comment"><p>A collection of mutations that an extension can apply to a process environment.</p>
</div>

#### Properties

<a name="EnvironmentVariableCollection.description"></a><span class="ts" id=3106 data-target="#details-3106" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">description</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#MarkdownString">MarkdownString</a></span>
<div class="details collapse" id="details-3106">
<div class="comment"><p>A description for the environment variable collection, this will be used to describe the
changes in the UI.</p>
</div>
</div>

<a name="EnvironmentVariableCollection.persistent"></a><span class="ts" id=3105 data-target="#details-3105" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">persistent</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-3105">
<div class="comment"><p>Whether the collection should be cached for the workspace and applied to the terminal
across window reloads. When true the collection will be active immediately such when the
window reloads. Additionally, this API will return the cached version if it exists. The
collection will be invalidated when the extension is uninstalled or when the collection
is cleared. Defaults to true.</p>
</div>
</div>

#### Methods

## <a name="EnvironmentVariableCollection"></a><span class="code-item" id=3104>EnvironmentVariableCollection</span> (cont. 1)

<a name="EnvironmentVariableCollection.append"></a><span class="ts" id=3113 data-target="#details-3113" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">append</span><span>(</span><span class="ident">variable</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">options</span><span>?</span><span>: </span><a class="type-ref" href="#EnvironmentVariableMutatorOptions">EnvironmentVariableMutatorOptions</a><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-3113">
<div class="comment"><p>Append a value to an environment variable.</p>
<p>Note that an extension can only make a single change to any one variable, so this will
overwrite any previous calls to replace, append or prepend.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">variable</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The variable to append to.</p>
</div></td></tr>
<tr><td><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The value to append to the variable.</p>
</div></td></tr>
<tr><td><span class="ident">options</span><span>?</span><span>: </span><a class="type-ref" href="#EnvironmentVariableMutatorOptions">EnvironmentVariableMutatorOptions</a></td><td><div class="comment"><p>Options applied to the mutator, when no options are provided this will
default to <code>{ applyAtProcessCreation: true }</code>.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
