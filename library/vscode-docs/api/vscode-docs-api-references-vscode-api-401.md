---
title: "VS Code API: <a name=\"MarkdownString\"></a><span class=\"code-item\" id=700>MarkdownString</span> (cont. 5)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"MarkdownString\"></a><span class=\"code-item\" id=700>MarkdownString</span> (cont. 5)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-400.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-402.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="MarkdownString"></a><span class="code-item" id=700>MarkdownString</span> (cont. 5).

## <a name="MarkdownString"></a><span class="code-item" id=700>MarkdownString</span> (cont. 5)

<a name="MarkdownString.isTrusted"></a><span class="ts" id=706 data-target="#details-706" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">isTrusted</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span> &#124; {enabledCommands: readonly <span class="type-intrinsic">string</span>[]}</span>
<div class="details collapse" id="details-706">
<div class="comment"><p>Indicates that this markdown string is from a trusted source. Only <em>trusted</em>
markdown supports links that execute commands, e.g. <code>[Run it](command:myCommandId)</code>.</p>
<p>Defaults to <code>false</code> (commands are disabled).</p>
</div>
</div>

<a name="MarkdownString.supportHtml"></a><span class="ts" id=710 data-target="#details-710" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">supportHtml</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-710">
<div class="comment"><p>Indicates that this markdown string can contain raw html tags. Defaults to <code>false</code>.</p>
<p>When <code>supportHtml</code> is false, the markdown renderer will strip out any raw html tags
that appear in the markdown text. This means you can only use markdown syntax for rendering.</p>
<p>When <code>supportHtml</code> is true, the markdown render will also allow a safe subset of html tags
and attributes to be rendered. See <a href="https://github.com/microsoft/vscode/blob/6d2920473c6f13759c978dd89104c4270a83422d/src/vs/base/browser/markdownRenderer.ts#L296">https://github.com/microsoft/vscode/blob/6d2920473c6f13759c978dd89104c4270a83422d/src/vs/base/browser/markdownRenderer.ts#L296</a>
for a list of all supported tags and attributes.</p>
</div>
</div>

## <a name="MarkdownString"></a><span class="code-item" id=700>MarkdownString</span> (cont. 6)

<a name="MarkdownString.supportThemeIcons"></a><span class="ts" id=709 data-target="#details-709" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">supportThemeIcons</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-709">
<div class="comment"><p>Indicates that this markdown string can contain <a href="#ThemeIcon">ThemeIcons</a>, e.g. <code>$(zap)</code>.</p>
</div>
</div>

<a name="MarkdownString.value"></a><span class="ts" id=705 data-target="#details-705" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-705">
<div class="comment"><p>The markdown string.</p>
</div>
</div>

#### Methods
