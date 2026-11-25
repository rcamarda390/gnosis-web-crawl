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
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-282.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-284.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="EnvironmentVariableCollection"></a><span class="code-item" id=3104>EnvironmentVariableCollection</.

## <a name="EnvironmentVariableCollection"></a><span class="code-item" id=3104>EnvironmentVariableCollection</span> (cont. 2)

<a name="EnvironmentVariableCollection.clear"></a><span class="ts" id=3138 data-target="#details-3138" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">clear</span><span>(</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-3138">
<div class="comment"><p>Clears all mutators from this collection.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

<a name="EnvironmentVariableCollection.delete"></a><span class="ts" id=3135 data-target="#details-3135" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">delete</span><span>(</span><span class="ident">variable</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-3135">
<div class="comment"><p>Deletes this collection&#39;s mutator for a variable.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">variable</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The variable to delete the mutator for.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="EnvironmentVariableCollection"></a><span class="code-item" id=3104>EnvironmentVariableCollection</span> (cont. 3)

<a name="EnvironmentVariableCollection.forEach"></a><span class="ts" id=3126 data-target="#details-3126" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">forEach</span><span>(</span><span class="ident">callback</span><span>: </span>(variable: <span class="type-intrinsic">string</span>, mutator: <a class="type-ref" href="#EnvironmentVariableMutator">EnvironmentVariableMutator</a>, collection: <a class="type-ref" href="#EnvironmentVariableCollection">EnvironmentVariableCollection</a>) =&gt; <span class="type-intrinsic">any</span>, <span class="ident">thisArg</span><span>?</span><span>: </span><span class="type-intrinsic">any</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-3126">
<div class="comment"><p>Iterate over each mutator in this collection.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">callback</span><span>: </span>(variable: <span class="type-intrinsic">string</span>, mutator: <a class="type-ref" href="#EnvironmentVariableMutator">EnvironmentVariableMutator</a>, collection: <a class="type-ref" href="#EnvironmentVariableCollection">EnvironmentVariableCollection</a>) =&gt; <span class="type-intrinsic">any</span></td><td><div class="comment"><p>Function to execute for each entry.</p>
</div></td></tr>
<tr><td><span class="ident">thisArg</span><span>?</span><span>: </span><span class="type-intrinsic">any</span></td><td><div class="comment"><p>The <code>this</code> context used when invoking the handler function.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
