---
title: "VS Code API: <a name=\"TextEditorViewColumnChangeEvent\"></a><span class=\"code-item\" id=182>TextEditorViewColumnChangeEven"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TextEditorViewColumnChangeEvent\"></a><span class=\"code-item\" id=182>TextEditorViewColumnChangeEven."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-648.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-650.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TextEditorViewColumnChangeEvent"></a><span class="code-item" id=182>TextEditorViewColumnChangeEven.

## <a name="TextEditorViewColumnChangeEvent"></a><span class="code-item" id=182>TextEditorViewColumnChangeEvent</span>

<div class="comment"><p>Represents an event describing the change of a <a href="#TextEditor.viewColumn">text editor&#39;s view column</a>.</p>
</div>

#### Properties

<a name="TextEditorViewColumnChangeEvent.textEditor"></a><span class="ts" id=183 data-target="#details-183" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">textEditor</span><span>: </span><a class="type-ref" href="#TextEditor">TextEditor</a></span>
<div class="details collapse" id="details-183">
<div class="comment"><p>The <a href="#TextEditor">text editor</a> for which the view column has changed.</p>
</div>
</div>

<a name="TextEditorViewColumnChangeEvent.viewColumn"></a><span class="ts" id=184 data-target="#details-184" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">viewColumn</span><span>: </span><a class="type-ref" href="#ViewColumn">ViewColumn</a></span>
<div class="details collapse" id="details-184">
<div class="comment"><p>The new value for the <a href="#TextEditor.viewColumn">text editor&#39;s view column</a>.</p>
</div>
</div>

## <a name="TextEditorVisibleRangesChangeEvent"></a><span class="code-item" id=176>TextEditorVisibleRangesChangeEvent</span>

<div class="comment"><p>Represents an event describing the change in a <a href="#TextEditor.visibleRanges">text editor&#39;s visible ranges</a>.</p>
</div>

#### Properties

<a name="TextEditorVisibleRangesChangeEvent.textEditor"></a><span class="ts" id=177 data-target="#details-177" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">textEditor</span><span>: </span><a class="type-ref" href="#TextEditor">TextEditor</a></span>
<div class="details collapse" id="details-177">
<div class="comment"><p>The <a href="#TextEditor">text editor</a> for which the visible ranges have changed.</p>
</div>
</div>

<a name="TextEditorVisibleRangesChangeEvent.visibleRanges"></a><span class="ts" id=178 data-target="#details-178" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">visibleRanges</span><span>: </span>readonly <a class="type-ref" href="#Range">Range</a>[]</span>
<div class="details collapse" id="details-178">
<div class="comment"><p>The new value for the <a href="#TextEditor.visibleRanges">text editor&#39;s visible ranges</a>.</p>
</div>
</div>
