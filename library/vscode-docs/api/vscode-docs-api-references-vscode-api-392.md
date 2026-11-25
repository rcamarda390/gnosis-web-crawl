---
title: "VS Code API: <a name=\"Location\"></a><span class=\"code-item\" id=1736>Location</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"Location\"></a><span class=\"code-item\" id=1736>Location</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-391.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-393.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="Location"></a><span class="code-item" id=1736>Location</span>.

## <a name="Location"></a><span class="code-item" id=1736>Location</span>

<div class="comment"><p>Represents a location inside a resource, such as a line
inside a text file.</p>
</div>

#### Constructors

<a name="Location.Location"></a><span class="ts" id=1738 data-target="#details-1738" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Location</span><span>(</span><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a>, <span class="ident">rangeOrPosition</span><span>: </span><a class="type-ref" href="#Range">Range</a> &#124; <a class="type-ref" href="#Position">Position</a><span>)</span><span>: </span><a class="type-ref" href="#Location">Location</a></span>
<div class="details collapse" id="details-1738">
<div class="comment"><p>Creates a new location object.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>The resource identifier.</p>
</div></td></tr>
<tr><td><span class="ident">rangeOrPosition</span><span>: </span><a class="type-ref" href="#Range">Range</a> &#124; <a class="type-ref" href="#Position">Position</a></td><td><div class="comment"><p>The range or position. Positions will be converted to an empty range.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Location">Location</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="Location.range"></a><span class="ts" id=1742 data-target="#details-1742" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a></span>
<div class="details collapse" id="details-1742">
<div class="comment"><p>The document range of this location.</p>
</div>
</div>

## <a name="Location"></a><span class="code-item" id=1736>Location</span> (cont. 1)

<a name="Location.uri"></a><span class="ts" id=1741 data-target="#details-1741" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></span>
<div class="details collapse" id="details-1741">
<div class="comment"><p>The resource identifier of this location.</p>
</div>
</div>
