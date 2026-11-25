---
title: "VS Code API: <a name=\"FileCreateEvent\"></a><span class=\"code-item\" id=3310>FileCreateEvent</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"FileCreateEvent\"></a><span class=\"code-item\" id=3310>FileCreateEvent</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-300.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-302.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="FileCreateEvent"></a><span class="code-item" id=3310>FileCreateEvent</span>.

## <a name="FileCreateEvent"></a><span class="code-item" id=3310>FileCreateEvent</span>

<div class="comment"><p>An event that is fired after files are created.</p>
</div>

#### Properties

<a name="FileCreateEvent.files"></a><span class="ts" id=3311 data-target="#details-3311" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">files</span><span>: </span>readonly <a class="type-ref" href="#Uri">Uri</a>[]</span>
<div class="details collapse" id="details-3311">
<div class="comment"><p>The files that got created.</p>
</div>
</div>

## <a name="FileDecoration"></a><span class="code-item" id=2027>FileDecoration</span>

<div class="comment"><p>A file decoration represents metadata that can be rendered with a file.</p>
</div>

#### Constructors

<a name="FileDecoration.FileDecoration"></a><span class="ts" id=2029 data-target="#details-2029" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">FileDecoration</span><span>(</span><span class="ident">badge</span><span>?</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">tooltip</span><span>?</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">color</span><span>?</span><span>: </span><a class="type-ref" href="#ThemeColor">ThemeColor</a><span>)</span><span>: </span><a class="type-ref" href="#FileDecoration">FileDecoration</a></span>
<div class="details collapse" id="details-2029">
<div class="comment"><p>Creates a new decoration.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">badge</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>A letter that represents the decoration.</p>
</div></td></tr>
<tr><td><span class="ident">tooltip</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The tooltip of the decoration.</p>
</div></td></tr>
<tr><td><span class="ident">color</span><span>?</span><span>: </span><a class="type-ref" href="#ThemeColor">ThemeColor</a></td><td><div class="comment"><p>The color of the decoration.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#FileDecoration">FileDecoration</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties
