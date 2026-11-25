---
title: "VS Code API: <a name=\"SaveDialogOptions\"></a><span class=\"code-item\" id=541>SaveDialogOptions</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"SaveDialogOptions\"></a><span class=\"code-item\" id=541>SaveDialogOptions</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-499.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-501.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="SaveDialogOptions"></a><span class="code-item" id=541>SaveDialogOptions</span> (cont. 1).

## <a name="SaveDialogOptions"></a><span class="code-item" id=541>SaveDialogOptions</span> (cont. 1)

<a name="SaveDialogOptions.filters"></a><span class="ts" id=544 data-target="#details-544" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">filters</span><span>?</span><span>: </span></span>
<div class="details collapse" id="details-544">
<div class="comment"><p>A set of file filters that are used by the dialog. Each entry is a human-readable label,
like &quot;TypeScript&quot;, and an array of extensions, for example:</p>
<pre class="shiki" data-lang="ts" shiki-themes dark-plus light-plus" style="--shiki-dark:#D4D4D4;--shiki-light:#000000;--shiki-dark-bg:#1E1E1E;--shiki-light-bg:#FFFFFF" tabindex="0"><code><span class="line"><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">{</span></span>
<span class="line"><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">    'Images'</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">: [</span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">'png'</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">, </span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">'jpg'</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">],</span></span>
<span class="line"><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">    'TypeScript'</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">: [</span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">'ts'</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">, </span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">'tsx'</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">]</span></span>
<span class="line"><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">}</span></span></code></pre>
</div>
</div>

## <a name="SaveDialogOptions"></a><span class="code-item" id=541>SaveDialogOptions</span> (cont. 2)

<a name="SaveDialogOptions.saveLabel"></a><span class="ts" id=543 data-target="#details-543" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">saveLabel</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-543">
<div class="comment"><p>A human-readable string for the save button.</p>
</div>
</div>

<a name="SaveDialogOptions.title"></a><span class="ts" id=548 data-target="#details-548" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">title</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-548">
<div class="comment"><p>Dialog title.</p>
<p>This parameter might be ignored, as not all operating systems display a title on save dialogs
(for example, macOS).</p>
</div>
</div>
