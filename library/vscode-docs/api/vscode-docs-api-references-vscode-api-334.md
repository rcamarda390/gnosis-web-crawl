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
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-333.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-335.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="GlobalEnvironmentVariableCollection"></a><span class="code-item" id=3139>GlobalEnvironmentVariable.

## <a name="GlobalEnvironmentVariableCollection"></a><span class="code-item" id=3139>GlobalEnvironmentVariableCollection</span> (cont. 7)

<a name="GlobalEnvironmentVariableCollection.replace"></a><span class="ts" id=3146 data-target="#details-3146" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">replace</span><span>(</span><span class="ident">variable</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">options</span><span>?</span><span>: </span><a class="type-ref" href="#EnvironmentVariableMutatorOptions">EnvironmentVariableMutatorOptions</a><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-3146">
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

## <a name="GlobPattern"></a><span class="code-item" id=581>GlobPattern</span>

<div class="comment"><p>A file glob pattern to match file paths against. This can either be a glob pattern string
(like <code>/*.{ts,js}</code> or <code>*.{ts,js}</code>) or a <a href="#RelativePattern">relative pattern</a>.</p>
<p>Glob patterns can have the following syntax:</p>
<ul>
<li><code>*</code> to match zero or more characters in a path segment</li>
<li><code>?</code> to match on one character in a path segment</li>
<li><code></code> to match any number of path segments, including none</li>
<li><code>{}</code> to group conditions (e.g. <code>**/*.{ts,js}</code> matches all TypeScript and JavaScript files)</li>
<li><code>[]</code> to declare a range of characters to match in a path segment (e.g., <code>example.[0-9]</code> to match on <code>example.0</code>, <code>example.1</code>, …)</li>
<li><code>[!...]</code> to negate a range of characters to match in a path segment (e.g., <code>example.[!0-9]</code> to match on <code>example.a</code>, <code>example.b</code>, but not <code>example.0</code>)</li>
</ul>
<p>Note: a backslash (``) is not valid within a glob pattern. If you have an existing file
path to match against, consider to use the <a href="#RelativePattern">relative pattern</a> support
that takes care of converting any backslash into slash. Otherwise, make sure to convert
any backslash to slash when creating the glob pattern.</p>
</div>

<a name="GlobPattern"></a><span class="ts" id=581 data-target="#details-581" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">GlobPattern</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#RelativePattern">RelativePattern</a></span>
