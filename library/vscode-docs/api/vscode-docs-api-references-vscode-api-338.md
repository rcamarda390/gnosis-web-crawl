---
title: "VS Code API: <a name=\"IndentAction\"></a><span class=\"code-item\" id=1651>IndentAction</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"IndentAction\"></a><span class=\"code-item\" id=1651>IndentAction</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-337.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-339.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="IndentAction"></a><span class="code-item" id=1651>IndentAction</span>.

## <a name="IndentAction"></a><span class="code-item" id=1651>IndentAction</span>

<div class="comment"><p>Describes what to do with the indentation when pressing Enter.</p>
</div>

#### Enumeration Members

<a name="IndentAction.None"></a><span class="ts" id=1652 data-target="#details-1652" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">None</span><span>: </span><span class="type-literal">0</span></span>
<div class="details collapse" id="details-1652">
<div class="comment"><p>Insert new line and copy the previous line&#39;s indentation.</p>
</div>
</div>

<a name="IndentAction.Indent"></a><span class="ts" id=1653 data-target="#details-1653" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Indent</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-1653">
<div class="comment"><p>Insert new line and indent once (relative to the previous line&#39;s indentation).</p>
</div>
</div>

<a name="IndentAction.IndentOutdent"></a><span class="ts" id=1654 data-target="#details-1654" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">IndentOutdent</span><span>: </span><span class="type-literal">2</span></span>
<div class="details collapse" id="details-1654">
<div class="comment"><p>Insert two new lines:</p>
<ul>
<li>the first one indented which will hold the cursor</li>
<li>the second one at the same indentation level</li>
</ul>
</div>
</div>

<a name="IndentAction.Outdent"></a><span class="ts" id=1655 data-target="#details-1655" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Outdent</span><span>: </span><span class="type-literal">3</span></span>
<div class="details collapse" id="details-1655">
<div class="comment"><p>Insert new line and outdent once (relative to the previous line&#39;s indentation).</p>
</div>
</div>

## <a name="IndentationRule"></a><span class="code-item" id=1646>IndentationRule</span>

<div class="comment"><p>Describes indentation rules for a language.</p>
</div>

#### Properties

<a name="IndentationRule.decreaseIndentPattern"></a><span class="ts" id=1647 data-target="#details-1647" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">decreaseIndentPattern</span><span>: </span><span class="type-ref-ts">RegExp</span></span>
<div class="details collapse" id="details-1647">
<div class="comment"><p>If a line matches this pattern, then all the lines after it should be unindented once (until another rule matches).</p>
</div>
</div>

<a name="IndentationRule.increaseIndentPattern"></a><span class="ts" id=1648 data-target="#details-1648" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">increaseIndentPattern</span><span>: </span><span class="type-ref-ts">RegExp</span></span>
<div class="details collapse" id="details-1648">
<div class="comment"><p>If a line matches this pattern, then all the lines after it should be indented once (until another rule matches).</p>
</div>
</div>

<a name="IndentationRule.indentNextLinePattern"></a><span class="ts" id=1649 data-target="#details-1649" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">indentNextLinePattern</span><span>?</span><span>: </span><span class="type-ref-ts">RegExp</span></span>
<div class="details collapse" id="details-1649">
<div class="comment"><p>If a line matches this pattern, then <strong>only the next line</strong> after it should be indented once.</p>
</div>
</div>
