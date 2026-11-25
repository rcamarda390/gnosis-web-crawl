---
title: "VS Code API: <a name=\"NotebookCellOutput\"></a><span class=\"code-item\" id=3849>NotebookCellOutput</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"NotebookCellOutput\"></a><span class=\"code-item\" id=3849>NotebookCellOutput</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-418.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-420.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="NotebookCellOutput"></a><span class="code-item" id=3849>NotebookCellOutput</span> (cont. 1).

## <a name="NotebookCellOutput"></a><span class="code-item" id=3849>NotebookCellOutput</span> (cont. 1)

<a name="NotebookCellOutput.items"></a><span class="ts" id=3857 data-target="#details-3857" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">items</span><span>: </span><a class="type-ref" href="#NotebookCellOutputItem">NotebookCellOutputItem</a>[]</span>
<div class="details collapse" id="details-3857">
<div class="comment"><p>The output items of this output. Each item must represent the same result. <em>Note</em> that repeated
MIME types per output is invalid and that the editor will just pick one of them.</p>
<pre class="shiki" data-lang="ts" shiki-themes dark-plus light-plus" style="--shiki-dark:#D4D4D4;--shiki-light:#000000;--shiki-dark-bg:#1E1E1E;--shiki-light-bg:#FFFFFF" tabindex="0"><code><span class="line"><span style="--shiki-dark:#569CD6;--shiki-light:#0000FF">new</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080"> vscode</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26">NotebookCellOutput</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">([</span></span>
<span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">  vscode</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">NotebookCellOutputItem</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26">text</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">(</span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">'Hello'</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">, </span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">'text/plain'</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">),</span></span>

## <a name="NotebookCellOutput"></a><span class="code-item" id=3849>NotebookCellOutput</span> (cont. 2)

<span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">  vscode</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">NotebookCellOutputItem</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26">text</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">(</span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">'&#x3C;i>Hello&#x3C;/i>'</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">, </span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">'text/html'</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">),</span></span>
<span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">  vscode</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">NotebookCellOutputItem</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26">text</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">(</span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">'_Hello_'</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">, </span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">'text/markdown'</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">),</span></span>
