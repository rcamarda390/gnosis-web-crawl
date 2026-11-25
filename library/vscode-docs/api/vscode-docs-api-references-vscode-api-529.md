---
title: "VS Code API: <a name=\"SourceControl\"></a><span class=\"code-item\" id=4040>SourceControl</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"SourceControl\"></a><span class=\"code-item\" id=4040>SourceControl</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-528.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-530.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="SourceControl"></a><span class="code-item" id=4040>SourceControl</span>.

## <a name="SourceControl"></a><span class="code-item" id=4040>SourceControl</span>

<div class="comment"><p>An source control is able to provide <a href="#SourceControlResourceState">resource states</a>
to the editor and interact with the editor in several source control related ways.</p>
</div>

#### Properties

<a name="SourceControl.acceptInputCommand"></a><span class="ts" id=4048 data-target="#details-4048" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">acceptInputCommand</span><span>?</span><span>: </span><a class="type-ref" href="#Command">Command</a></span>
<div class="details collapse" id="details-4048">
<div class="comment"><p>Optional accept input command.</p>
<p>This command will be invoked when the user accepts the value
in the Source Control input.</p>
</div>
</div>

<a name="SourceControl.commitTemplate"></a><span class="ts" id=4047 data-target="#details-4047" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">commitTemplate</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4047">
<div class="comment"><p>Optional commit template string.</p>
<p>The Source Control viewlet will populate the Source Control
input with this value when appropriate.</p>
</div>
</div>

<a name="SourceControl.count"></a><span class="ts" id=4045 data-target="#details-4045" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">count</span><span>?</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-4045">
<div class="comment"><p>The UI-visible count of <a href="#SourceControlResourceState">resource states</a> of
this source control.</p>
<p>If undefined, this source control will</p>
<ul>
<li>display its UI-visible count as zero, and</li>
<li>contribute the count of its <a href="#SourceControlResourceState">resource states</a> to the UI-visible aggregated count for all source controls</li>
</ul>
</div>
</div>

## <a name="SourceControl"></a><span class="code-item" id=4040>SourceControl</span> (cont. 1)

<a name="SourceControl.id"></a><span class="ts" id=4041 data-target="#details-4041" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4041">
<div class="comment"><p>The id of this source control.</p>
</div>
</div>

<a name="SourceControl.inputBox"></a><span class="ts" id=4044 data-target="#details-4044" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">inputBox</span><span>: </span><a class="type-ref" href="#SourceControlInputBox">SourceControlInputBox</a></span>
<div class="details collapse" id="details-4044">
<div class="comment"><p>The <a href="#SourceControlInputBox">input box</a> for this source control.</p>
</div>
</div>

<a name="SourceControl.label"></a><span class="ts" id=4042 data-target="#details-4042" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4042">
<div class="comment"><p>The human-readable label of this source control.</p>
</div>
</div>

<a name="SourceControl.quickDiffProvider"></a><span class="ts" id=4046 data-target="#details-4046" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">quickDiffProvider</span><span>?</span><span>: </span><a class="type-ref" href="#QuickDiffProvider">QuickDiffProvider</a></span>
<div class="details collapse" id="details-4046">
<div class="comment"><p>An optional <a href="#QuickDiffProvider">quick diff provider</a>.</p>
</div>
</div>
