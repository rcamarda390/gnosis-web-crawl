---
title: "VS Code API: <a name=\"SyntaxTokenType\"></a><span class=\"code-item\" id=1665>SyntaxTokenType</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"SyntaxTokenType\"></a><span class=\"code-item\" id=1665>SyntaxTokenType</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-544.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-546.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="SyntaxTokenType"></a><span class="code-item" id=1665>SyntaxTokenType</span>.

## <a name="SyntaxTokenType"></a><span class="code-item" id=1665>SyntaxTokenType</span>

<div class="comment"><p>Enumeration of commonly encountered syntax token types.</p>
</div>

#### Enumeration Members

<a name="SyntaxTokenType.Other"></a><span class="ts" id=1666 data-target="#details-1666" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Other</span><span>: </span><span class="type-literal">0</span></span>
<div class="details collapse" id="details-1666">
<div class="comment"><p>Everything except tokens that are part of comments, string literals and regular expressions.</p>
</div>
</div>

<a name="SyntaxTokenType.Comment"></a><span class="ts" id=1667 data-target="#details-1667" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Comment</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-1667">
<div class="comment"><p>A comment.</p>
</div>
</div>

<a name="SyntaxTokenType.String"></a><span class="ts" id=1668 data-target="#details-1668" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">String</span><span>: </span><span class="type-literal">2</span></span>
<div class="details collapse" id="details-1668">
<div class="comment"><p>A string literal.</p>
</div>
</div>

<a name="SyntaxTokenType.RegEx"></a><span class="ts" id=1669 data-target="#details-1669" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">RegEx</span><span>: </span><span class="type-literal">3</span></span>
<div class="details collapse" id="details-1669">
<div class="comment"><p>A regular expression.</p>
</div>
</div>

## <a name="Tab"></a><span class="code-item" id=4758>Tab</span>

<div class="comment"><p>Represents a tab within a <a href="#TabGroup">group of tabs</a>.
Tabs are merely the graphical representation within the editor area.
A backing editor is not a guarantee.</p>
</div>

#### Properties

<a name="Tab.group"></a><span class="ts" id=4760 data-target="#details-4760" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">group</span><span>: </span><a class="type-ref" href="#TabGroup">TabGroup</a></span>
<div class="details collapse" id="details-4760">
<div class="comment"><p>The group which the tab belongs to.</p>
</div>
</div>

<a name="Tab.input"></a><span class="ts" id=4761 data-target="#details-4761" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">input</span><span>: </span><span class="type-intrinsic">unknown</span></span>
<div class="details collapse" id="details-4761">
<div class="comment"><p>Defines the structure of the tab i.e. text, notebook, custom, etc.
Resource and other useful properties are defined on the tab kind.</p>
</div>
</div>

<a name="Tab.isActive"></a><span class="ts" id=4762 data-target="#details-4762" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">isActive</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-4762">
<div class="comment"><p>Whether or not the tab is currently active.
This is dictated by being the selected tab in the group.</p>
</div>
</div>

<a name="Tab.isDirty"></a><span class="ts" id=4763 data-target="#details-4763" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">isDirty</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-4763">
<div class="comment"><p>Whether or not the dirty indicator is present on the tab.</p>
</div>
</div>
