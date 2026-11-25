---
title: "VS Code API: <a name=\"TextDocument\"></a><span class=\"code-item\" id=15>TextDocument</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TextDocument\"></a><span class=\"code-item\" id=15>TextDocument</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-624.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-626.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TextDocument"></a><span class="code-item" id=15>TextDocument</span>.

## <a name="TextDocument"></a><span class="code-item" id=15>TextDocument</span>

<div class="comment"><p>Represents a text document, such as a source file. Text documents have
<a href="#TextLine">lines</a> and knowledge about an underlying resource like a file.</p>
</div>

#### Properties

<a name="TextDocument.encoding"></a><span class="ts" id=20 data-target="#details-20" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">encoding</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-20">
<div class="comment"><p>The file encoding of this document that will be used when the document is saved.</p>
<p>Use the <a href="#workspace.onDidChangeTextDocument">onDidChangeTextDocument</a>-event to
get notified when the document encoding changes.</p>
<p>Note that the possible encoding values are currently defined as any of the following:
&#39;utf8&#39;, &#39;utf8bom&#39;, &#39;utf16le&#39;, &#39;utf16be&#39;, &#39;windows1252&#39;, &#39;iso88591&#39;, &#39;iso88593&#39;,
&#39;iso885915&#39;, &#39;macroman&#39;, &#39;cp437&#39;, &#39;windows1256&#39;, &#39;iso88596&#39;, &#39;windows1257&#39;,
&#39;iso88594&#39;, &#39;iso885914&#39;, &#39;windows1250&#39;, &#39;iso88592&#39;, &#39;cp852&#39;, &#39;windows1251&#39;,
&#39;cp866&#39;, &#39;cp1125&#39;, &#39;iso88595&#39;, &#39;koi8r&#39;, &#39;koi8u&#39;, &#39;iso885913&#39;, &#39;windows1253&#39;,
&#39;iso88597&#39;, &#39;windows1255&#39;, &#39;iso88598&#39;, &#39;iso885910&#39;, &#39;iso885916&#39;, &#39;windows1254&#39;,
&#39;iso88599&#39;, &#39;windows1258&#39;, &#39;gbk&#39;, &#39;gb18030&#39;, &#39;cp950&#39;, &#39;big5hkscs&#39;, &#39;shiftjis&#39;,
&#39;eucjp&#39;, &#39;euckr&#39;, &#39;windows874&#39;, &#39;iso885911&#39;, &#39;koi8ru&#39;, &#39;koi8t&#39;, &#39;gb2312&#39;,
&#39;cp865&#39;, &#39;cp850&#39;, &#39;cp857&#39;.</p>
</div>
</div>

## <a name="TextDocument"></a><span class="code-item" id=15>TextDocument</span> (cont. 1)

<a name="TextDocument.eol"></a><span class="ts" id=26 data-target="#details-26" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">eol</span><span>: </span><a class="type-ref" href="#EndOfLine">EndOfLine</a></span>
<div class="details collapse" id="details-26">
<div class="comment"><p>The <a href="#EndOfLine">end of line</a> sequence that is predominately
used in this document.</p>
</div>
</div>

<a name="TextDocument.fileName"></a><span class="ts" id=17 data-target="#details-17" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">fileName</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-17">
<div class="comment"><p>The file system path of the associated resource. Shorthand
notation for <a href="#TextDocument.uri">TextDocument.uri.fsPath</a>. Independent of the uri scheme.</p>
</div>
</div>

<a name="TextDocument.isClosed"></a><span class="ts" id=23 data-target="#details-23" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">isClosed</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-23">
<div class="comment"><p><code>true</code> if the document has been closed. A closed document isn&#39;t synchronized anymore
and won&#39;t be re-used when the same resource is opened again.</p>
</div>
</div>

<a name="TextDocument.isDirty"></a><span class="ts" id=22 data-target="#details-22" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">isDirty</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-22">
<div class="comment"><p><code>true</code> if there are unpersisted changes.</p>
</div>
</div>
