---
title: "VS Code API: <a name=\"QuickPick\"></a><span class=\"code-item\" id=3203>QuickPick&lt;T&gt;</span> (cont. 7)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"QuickPick\"></a><span class=\"code-item\" id=3203>QuickPick&lt;T&gt;</span> (cont. 7)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-485.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-487.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="QuickPick"></a><span class="code-item" id=3203>QuickPick&lt;T&gt;</span> (cont. 7).

## <a name="QuickPick"></a><span class="code-item" id=3203>QuickPick&lt;T&gt;</span> (cont. 7)

<a name="QuickPick.dispose"></a><span class="ts" id=3234 data-target="#details-3234" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">dispose</span><span>(</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-3234">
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

<a name="QuickPick.hide"></a><span class="ts" id=3231 data-target="#details-3231" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">hide</span><span>(</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-3231">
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

## <a name="QuickPick"></a><span class="code-item" id=3203>QuickPick&lt;T&gt;</span> (cont. 8)

<a name="QuickPick.show"></a><span class="ts" id=3229 data-target="#details-3229" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">show</span><span>(</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-3229">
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
