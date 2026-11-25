---
title: "VS Code API: <a name=\"SymbolInformation\"></a><span class=\"code-item\" id=833>SymbolInformation</span> (cont. 3)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"SymbolInformation\"></a><span class=\"code-item\" id=833>SymbolInformation</span> (cont. 3)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-540.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-542.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="SymbolInformation"></a><span class="code-item" id=833>SymbolInformation</span> (cont. 3).

## <a name="SymbolInformation"></a><span class="code-item" id=833>SymbolInformation</span> (cont. 3)

<tr><td><span class="ident">containerName</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The name of the symbol containing the symbol.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#SymbolInformation">SymbolInformation</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="SymbolInformation.containerName"></a><span class="ts" id=847 data-target="#details-847" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">containerName</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-847">
<div class="comment"><p>The name of the symbol containing this symbol.</p>
</div>
</div>

<a name="SymbolInformation.kind"></a><span class="ts" id=848 data-target="#details-848" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">kind</span><span>: </span><a class="type-ref" href="#SymbolKind">SymbolKind</a></span>
<div class="details collapse" id="details-848">
<div class="comment"><p>The kind of this symbol.</p>
</div>
</div>

<a name="SymbolInformation.location"></a><span class="ts" id=850 data-target="#details-850" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">location</span><span>: </span><a class="type-ref" href="#Location">Location</a></span>
<div class="details collapse" id="details-850">
<div class="comment"><p>The location of this symbol.</p>
</div>
</div>

<a name="SymbolInformation.name"></a><span class="ts" id=846 data-target="#details-846" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-846">
<div class="comment"><p>The name of this symbol.</p>
</div>
</div>

## <a name="SymbolInformation"></a><span class="code-item" id=833>SymbolInformation</span> (cont. 4)

<a name="SymbolInformation.tags"></a><span class="ts" id=849 data-target="#details-849" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">tags</span><span>?</span><span>: </span>readonly <a class="type-ref" href="#SymbolTag">SymbolTag</a>[]</span>
<div class="details collapse" id="details-849">
<div class="comment"><p>Tags for this symbol.</p>
</div>
</div>
