---
title: "VS Code API: <a name=\"OutputChannel\"></a><span class=\"code-item\" id=1839>OutputChannel</span> (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"OutputChannel\"></a><span class=\"code-item\" id=1839>OutputChannel</span> (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-452.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-454.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="OutputChannel"></a><span class="code-item" id=1839>OutputChannel</span> (cont. 2).

## <a name="OutputChannel"></a><span class="code-item" id=1839>OutputChannel</span> (cont. 2)

<a name="OutputChannel.dispose"></a><span class="ts" id=1861 data-target="#details-1861" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">dispose</span><span>(</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-1861">
<div class="comment"><p>Dispose and free associated resources.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

<a name="OutputChannel.hide"></a><span class="ts" id=1859 data-target="#details-1859" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">hide</span><span>(</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-1859">
<div class="comment"><p>Hide this channel from the UI.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="OutputChannel"></a><span class="code-item" id=1839>OutputChannel</span> (cont. 3)

<a name="OutputChannel.replace"></a><span class="ts" id=1848 data-target="#details-1848" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">replace</span><span>(</span><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-1848">
<div class="comment"><p>Replaces all output from the channel with the given value.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>A string, falsy values will not be printed.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="OutputChannel"></a><span class="code-item" id=1839>OutputChannel</span> (cont. 4)

<a name="OutputChannel.show"></a><span class="ts" id=1853 data-target="#details-1853" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">show</span><span>(</span><span class="ident">preserveFocus</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-1853">
<div class="comment"><p>Reveal this channel in the UI.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">preserveFocus</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></td><td><div class="comment"><p>When <code>true</code> the channel will not take focus.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
