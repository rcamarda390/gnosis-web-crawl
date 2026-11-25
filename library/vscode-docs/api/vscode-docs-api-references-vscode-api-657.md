---
title: "VS Code API: <a name=\"ThemeColor\"></a><span class=\"code-item\" id=238>ThemeColor</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"ThemeColor\"></a><span class=\"code-item\" id=238>ThemeColor</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-656.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-658.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="ThemeColor"></a><span class="code-item" id=238>ThemeColor</span>.

## <a name="ThemeColor"></a><span class="code-item" id=238>ThemeColor</span>

<div class="comment"><p>A reference to one of the workbench colors as defined in <a href="https://code.visualstudio.com/api/references/theme-color">https://code.visualstudio.com/api/references/theme-color</a>.
Using a theme color is preferred over a custom color as it gives theme authors and users the possibility to change the color.</p>
</div>

#### Constructors

<a name="ThemeColor.ThemeColor"></a><span class="ts" id=240 data-target="#details-240" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">ThemeColor</span><span>(</span><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#ThemeColor">ThemeColor</a></span>
<div class="details collapse" id="details-240">
<div class="comment"><p>Creates a reference to a theme color.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>of the color. The available colors are listed in <a href="https://code.visualstudio.com/api/references/theme-color">https://code.visualstudio.com/api/references/theme-color</a>.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ThemeColor">ThemeColor</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="ThemeColor.id"></a><span class="ts" id=242 data-target="#details-242" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-242">
<div class="comment"><p>The id of this color.</p>
</div>
</div>

## <a name="ThemeIcon"></a><span class="code-item" id=243>ThemeIcon</span>

<div class="comment"><p>A reference to a named icon. Currently, <a href="#ThemeIcon.File">File</a>, <a href="#ThemeIcon.Folder">Folder</a>,
and <a href="https://code.visualstudio.com/api/references/icons-in-labels#icon-listing">ThemeIcon ids</a> are supported.
Using a theme icon is preferred over a custom icon as it gives product theme authors the possibility to change the icons.</p>
<p><em>Note</em> that theme icons can also be rendered inside labels and descriptions. Places that support theme icons spell this out
and they use the <code>$(&lt;name&gt;)</code>-syntax, for instance <code>quickPick.label = &quot;Hello World $(globe)&quot;</code>.</p>
</div>

#### Static

<a name="ThemeIcon.File"></a><span class="ts" id=244 data-target="#details-244" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">File</span><span>: </span><a class="type-ref" href="#ThemeIcon">ThemeIcon</a></span>
<div class="details collapse" id="details-244">
<div class="comment"><p>Reference to an icon representing a file. The icon is taken from the current file icon theme or a placeholder icon is used.</p>
</div>
</div>

<a name="ThemeIcon.Folder"></a><span class="ts" id=245 data-target="#details-245" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Folder</span><span>: </span><a class="type-ref" href="#ThemeIcon">ThemeIcon</a></span>
<div class="details collapse" id="details-245">
<div class="comment"><p>Reference to an icon representing a folder. The icon is taken from the current file icon theme or a placeholder icon is used.</p>
</div>
</div>

#### Constructors
