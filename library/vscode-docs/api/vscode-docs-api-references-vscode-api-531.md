---
title: "VS Code API: <a name=\"SourceControlInputBox\"></a><span class=\"code-item\" id=4008>SourceControlInputBox</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"SourceControlInputBox\"></a><span class=\"code-item\" id=4008>SourceControlInputBox</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-530.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-532.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="SourceControlInputBox"></a><span class="code-item" id=4008>SourceControlInputBox</span>.

## <a name="SourceControlInputBox"></a><span class="code-item" id=4008>SourceControlInputBox</span>

<div class="comment"><p>Represents the input box in the Source Control viewlet.</p>
</div>

#### Properties

<a name="SourceControlInputBox.enabled"></a><span class="ts" id=4011 data-target="#details-4011" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">enabled</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-4011">
<div class="comment"><p>Controls whether the input box is enabled (default is <code>true</code>).</p>
</div>
</div>

<a name="SourceControlInputBox.placeholder"></a><span class="ts" id=4010 data-target="#details-4010" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">placeholder</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4010">
<div class="comment"><p>A string to show as placeholder in the input box to guide the user.</p>
</div>
</div>

<a name="SourceControlInputBox.value"></a><span class="ts" id=4009 data-target="#details-4009" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4009">
<div class="comment"><p>Setter and getter for the contents of the input box.</p>
</div>
</div>

<a name="SourceControlInputBox.visible"></a><span class="ts" id=4012 data-target="#details-4012" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">visible</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-4012">
<div class="comment"><p>Controls whether the input box is visible (default is <code>true</code>).</p>
</div>
</div>

## <a name="SourceControlResourceDecorations"></a><span class="code-item" id=4020>SourceControlResourceDecorations</span>

<div class="comment"><p>The decorations for a <a href="#SourceControlResourceState">source control resource state</a>.
Can be independently specified for light and dark themes.</p>
</div>

#### Properties

<a name="SourceControlResourceDecorations.dark"></a><span class="ts" id=4025 data-target="#details-4025" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">dark</span><span>?</span><span>: </span><a class="type-ref" href="#SourceControlResourceThemableDecorations">SourceControlResourceThemableDecorations</a></span>
<div class="details collapse" id="details-4025">
<div class="comment"><p>The dark theme decorations.</p>
</div>
</div>

<a name="SourceControlResourceDecorations.faded"></a><span class="ts" id=4022 data-target="#details-4022" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">faded</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-4022">
<div class="comment"><p>Whether the <a href="#SourceControlResourceState">source control resource state</a> should
be faded in the UI.</p>
</div>
</div>

<a name="SourceControlResourceDecorations.iconPath"></a><span class="ts" id=4026 data-target="#details-4026" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">iconPath</span><span>?</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#Uri">Uri</a> &#124; <a class="type-ref" href="#ThemeIcon">ThemeIcon</a></span>
<div class="details collapse" id="details-4026">
<div class="comment"><p>The icon path for a specific
<a href="#SourceControlResourceState">source control resource state</a>.</p>
</div>
</div>
