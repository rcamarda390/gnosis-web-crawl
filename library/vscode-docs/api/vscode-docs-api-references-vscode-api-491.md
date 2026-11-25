---
title: "VS Code API: <a name=\"QuickPickOptions\"></a><span class=\"code-item\" id=516>QuickPickOptions</span> (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"QuickPickOptions\"></a><span class=\"code-item\" id=516>QuickPickOptions</span> (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-490.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-492.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="QuickPickOptions"></a><span class="code-item" id=516>QuickPickOptions</span> (cont. 2).

## <a name="QuickPickOptions"></a><span class="code-item" id=516>QuickPickOptions</span> (cont. 2)

<a name="QuickPickOptions.placeHolder"></a><span class="ts" id=520 data-target="#details-520" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">placeHolder</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-520">
<div class="comment"><p>An optional string to show as placeholder in the input box to guide the user.</p>
</div>
</div>

<a name="QuickPickOptions.prompt"></a><span class="ts" id=521 data-target="#details-521" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">prompt</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-521">
<div class="comment"><p>Optional text that provides instructions or context to the user.</p>
<p>The prompt is displayed below the input box and above the list of items.</p>
</div>
</div>

<a name="QuickPickOptions.title"></a><span class="ts" id=517 data-target="#details-517" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">title</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-517">
<div class="comment"><p>An optional title for the quick pick.</p>
</div>
</div>

## <a name="Range"></a><span class="code-item" id=95>Range</span>

<div class="comment"><p>A range represents an ordered pair of two positions.
It is guaranteed that <a href="#Range.start">start</a>.isBeforeOrEqual(<a href="#Range.end">end</a>)</p>
<p>Range objects are <strong>immutable</strong>. Use the <a href="#Range.with">with</a>,
<a href="#Range.intersection">intersection</a>, or <a href="#Range.union">union</a> methods
to derive new ranges from an existing range.</p>
</div>

#### Constructors

<a name="Range.Range"></a><span class="ts" id=97 data-target="#details-97" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Range</span><span>(</span><span class="ident">start</span><span>: </span><a class="type-ref" href="#Position">Position</a>, <span class="ident">end</span><span>: </span><a class="type-ref" href="#Position">Position</a><span>)</span><span>: </span><a class="type-ref" href="#Range">Range</a></span>
<div class="details collapse" id="details-97">
<div class="comment"><p>Create a new range from two positions. If <code>start</code> is not
before or equal to <code>end</code>, the values will be swapped.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">start</span><span>: </span><a class="type-ref" href="#Position">Position</a></td><td><div class="comment"><p>A position.</p>
</div></td></tr>
<tr><td><span class="ident">end</span><span>: </span><a class="type-ref" href="#Position">Position</a></td><td><div class="comment"><p>A position.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Range">Range</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
