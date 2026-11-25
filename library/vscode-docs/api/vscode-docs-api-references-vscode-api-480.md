---
title: "VS Code API: <a name=\"QuickInput\"></a><span class=\"code-item\" id=3189>QuickInput</span> (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"QuickInput\"></a><span class=\"code-item\" id=3189>QuickInput</span> (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-479.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-481.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="QuickInput"></a><span class="code-item" id=3189>QuickInput</span> (cont. 2).

## <a name="QuickInput"></a><span class="code-item" id=3189>QuickInput</span> (cont. 2)

<a name="QuickInput.step"></a><span class="ts" id=3191 data-target="#details-3191" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">step</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-3191">
<div class="comment"><p>An optional current step count for multi-step input flows.</p>
</div>
</div>

<a name="QuickInput.title"></a><span class="ts" id=3190 data-target="#details-3190" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">title</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-3190">
<div class="comment"><p>An optional title for the input UI.</p>
</div>
</div>

<a name="QuickInput.totalSteps"></a><span class="ts" id=3192 data-target="#details-3192" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">totalSteps</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-3192">
<div class="comment"><p>An optional total step count for multi-step input flows.</p>
</div>
</div>

#### Methods

## <a name="QuickInput"></a><span class="code-item" id=3189>QuickInput</span> (cont. 3)

<a name="QuickInput.dispose"></a><span class="ts" id=3202 data-target="#details-3202" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">dispose</span><span>(</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-3202">
<div class="comment"><p>Dispose of this input UI and any associated resources.</p>
<p>If it is still visible, it is first hidden. After this call the input UI is no longer functional
and no additional methods or properties on it should be accessed. Instead a new input UI should
be created.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

<a name="QuickInput.hide"></a><span class="ts" id=3199 data-target="#details-3199" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">hide</span><span>(</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-3199">
<div class="comment"><p>Hides this input UI.</p>
<p>This will also fire an <a href="#QuickInput.onDidHide">onDidHide</a> event.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="QuickInput"></a><span class="code-item" id=3189>QuickInput</span> (cont. 4)

<a name="QuickInput.show"></a><span class="ts" id=3197 data-target="#details-3197" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">show</span><span>(</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-3197">
<div class="comment"><p>Makes the input UI visible in its current configuration.</p>
<p>Any other input UI will first fire an <a href="#QuickInput.onDidHide">onDidHide</a> event.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
