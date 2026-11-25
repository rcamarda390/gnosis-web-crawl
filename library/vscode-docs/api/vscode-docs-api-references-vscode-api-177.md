---
title: "VS Code API: <a name=\"ColorPresentation\"></a><span class=\"code-item\" id=1379>ColorPresentation</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"ColorPresentation\"></a><span class=\"code-item\" id=1379>ColorPresentation</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-176.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-178.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="ColorPresentation"></a><span class="code-item" id=1379>ColorPresentation</span> (cont. 1).

## <a name="ColorPresentation"></a><span class="code-item" id=1379>ColorPresentation</span> (cont. 1)

<a name="ColorPresentation.additionalTextEdits"></a><span class="ts" id=1385 data-target="#details-1385" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">additionalTextEdits</span><span>?</span><span>: </span><a class="type-ref" href="#TextEdit">TextEdit</a>[]</span>
<div class="details collapse" id="details-1385">
<div class="comment"><p>An optional array of additional <a href="#TextEdit">text edits</a> that are applied when
selecting this color presentation. Edits must not overlap with the main <a href="#ColorPresentation.textEdit">edit</a> nor with themselves.</p>
</div>
</div>

<a name="ColorPresentation.label"></a><span class="ts" id=1383 data-target="#details-1383" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-1383">
<div class="comment"><p>The label of this color presentation. It will be shown on the color
picker header. By default this is also the text that is inserted when selecting
this color presentation.</p>
</div>
</div>

<a name="ColorPresentation.textEdit"></a><span class="ts" id=1384 data-target="#details-1384" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">textEdit</span><span>?</span><span>: </span><a class="type-ref" href="#TextEdit">TextEdit</a></span>
<div class="details collapse" id="details-1384">
<div class="comment"><p>An <a href="#TextEdit">edit</a> which is applied to a document when selecting
this presentation for the color.  When <code>falsy</code> the <a href="#ColorPresentation.label">label</a>
is used.</p>
</div>
</div>

## <a name="ColorTheme"></a><span class="code-item" id=2124>ColorTheme</span>

<div class="comment"><p>Represents a color theme.</p>
</div>

#### Properties

<a name="ColorTheme.kind"></a><span class="ts" id=2125 data-target="#details-2125" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">kind</span><span>: </span><a class="type-ref" href="#ColorThemeKind">ColorThemeKind</a></span>
<div class="details collapse" id="details-2125">
<div class="comment"><p>The kind of this color theme: light, dark, high contrast dark and high contrast light.</p>
</div>
</div>

## <a name="ColorThemeKind"></a><span class="code-item" id=2119>ColorThemeKind</span>

<div class="comment"><p>Represents a color theme kind.</p>
</div>

#### Enumeration Members

<a name="ColorThemeKind.Light"></a><span class="ts" id=2120 data-target="#details-2120" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Light</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-2120">
<div class="comment"><p>A light color theme.</p>
</div>
</div>

<a name="ColorThemeKind.Dark"></a><span class="ts" id=2121 data-target="#details-2121" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Dark</span><span>: </span><span class="type-literal">2</span></span>
<div class="details collapse" id="details-2121">
<div class="comment"><p>A dark color theme.</p>
</div>
</div>

<a name="ColorThemeKind.HighContrast"></a><span class="ts" id=2122 data-target="#details-2122" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">HighContrast</span><span>: </span><span class="type-literal">3</span></span>
<div class="details collapse" id="details-2122">
<div class="comment"><p>A dark high contrast color theme.</p>
</div>
</div>

<a name="ColorThemeKind.HighContrastLight"></a><span class="ts" id=2123 data-target="#details-2123" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">HighContrastLight</span><span>: </span><span class="type-literal">4</span></span>
<div class="details collapse" id="details-2123">
<div class="comment"><p>A light high contrast color theme.</p>
</div>
</div>
