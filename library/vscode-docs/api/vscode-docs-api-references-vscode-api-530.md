---
title: "VS Code API: <a name=\"SourceControl\"></a><span class=\"code-item\" id=4040>SourceControl</span> (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"SourceControl\"></a><span class=\"code-item\" id=4040>SourceControl</span> (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-529.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-531.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="SourceControl"></a><span class="code-item" id=4040>SourceControl</span> (cont. 2).

## <a name="SourceControl"></a><span class="code-item" id=4040>SourceControl</span> (cont. 2)

<a name="SourceControl.rootUri"></a><span class="ts" id=4043 data-target="#details-4043" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">rootUri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></span>
<div class="details collapse" id="details-4043">
<div class="comment"><p>The (optional) Uri of the root of this source control.</p>
</div>
</div>

<a name="SourceControl.statusBarCommands"></a><span class="ts" id=4049 data-target="#details-4049" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">statusBarCommands</span><span>?</span><span>: </span><a class="type-ref" href="#Command">Command</a>[]</span>
<div class="details collapse" id="details-4049">
<div class="comment"><p>Optional status bar commands.</p>
<p>These commands will be displayed in the editor&#39;s status bar.</p>
</div>
</div>

#### Methods

## <a name="SourceControl"></a><span class="code-item" id=4040>SourceControl</span> (cont. 3)

<a name="SourceControl.createResourceGroup"></a><span class="ts" id=4051 data-target="#details-4051" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">createResourceGroup</span><span>(</span><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#SourceControlResourceGroup">SourceControlResourceGroup</a></span>
<div class="details collapse" id="details-4051">
<div class="comment"><p>Create a new <a href="#SourceControlResourceGroup">resource group</a>.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"></div></td></tr>
<tr><td><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"></div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#SourceControlResourceGroup">SourceControlResourceGroup</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

<a name="SourceControl.dispose"></a><span class="ts" id=4055 data-target="#details-4055" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">dispose</span><span>(</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-4055">
<div class="comment"><p>Dispose this source control.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
