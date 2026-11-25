---
title: "VS Code API: <a name=\"DocumentSymbolProviderMetadata\"></a><span class=\"code-item\" id=871>DocumentSymbolProviderMetadata<"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"DocumentSymbolProviderMetadata\"></a><span class=\"code-item\" id=871>DocumentSymbolProviderMetadata<."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-280.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-282.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DocumentSymbolProviderMetadata"></a><span class="code-item" id=871>DocumentSymbolProviderMetadata<.

## <a name="DocumentSymbolProviderMetadata"></a><span class="code-item" id=871>DocumentSymbolProviderMetadata</span>

<div class="comment"><p>Metadata about a document symbol provider.</p>
</div>

#### Properties

<a name="DocumentSymbolProviderMetadata.label"></a><span class="ts" id=872 data-target="#details-872" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">label</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-872">
<div class="comment"><p>A human-readable string that is shown when multiple outlines trees show for one document.</p>
</div>
</div>

## <a name="EndOfLine"></a><span class="code-item" id=373>EndOfLine</span>

<div class="comment"><p>Represents an end of line character sequence in a <a href="#TextDocument">document</a>.</p>
</div>

#### Enumeration Members

<a name="EndOfLine.LF"></a><span class="ts" id=374 data-target="#details-374" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">LF</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-374">
<div class="comment"><p>The line feed <code>\n</code> character.</p>
</div>
</div>

<a name="EndOfLine.CRLF"></a><span class="ts" id=375 data-target="#details-375" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">CRLF</span><span>: </span><span class="type-literal">2</span></span>
<div class="details collapse" id="details-375">
<div class="comment"><p>The carriage return line feed <code>\r\n</code> sequence.</p>
</div>
</div>

## <a name="EnterAction"></a><span class="code-item" id=1656>EnterAction</span>

<div class="comment"><p>Describes what to do when pressing Enter.</p>
</div>

#### Properties

<a name="EnterAction.appendText"></a><span class="ts" id=1658 data-target="#details-1658" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">appendText</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-1658">
<div class="comment"><p>Describes text to be appended after the new line and after the indentation.</p>
</div>
</div>

<a name="EnterAction.indentAction"></a><span class="ts" id=1657 data-target="#details-1657" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">indentAction</span><span>: </span><a class="type-ref" href="#IndentAction">IndentAction</a></span>
<div class="details collapse" id="details-1657">
<div class="comment"><p>Describe what to do with the indentation.</p>
</div>
</div>

<a name="EnterAction.removeText"></a><span class="ts" id=1659 data-target="#details-1659" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">removeText</span><span>?</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-1659">
<div class="comment"><p>Describes the number of characters to remove from the new line&#39;s indentation.</p>
</div>
</div>
