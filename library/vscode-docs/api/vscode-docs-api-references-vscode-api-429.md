---
title: "VS Code API: <a name=\"NotebookController\"></a><span class=\"code-item\" id=3908>NotebookController</span> (cont. 7)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"NotebookController\"></a><span class=\"code-item\" id=3908>NotebookController</span> (cont. 7)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-428.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-430.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="NotebookController"></a><span class="code-item" id=3908>NotebookController</span> (cont. 7).

## <a name="NotebookController"></a><span class="code-item" id=3908>NotebookController</span> (cont. 7)

<a name="NotebookController.supportedLanguages"></a><span class="ts" id=3911 data-target="#details-3911" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">supportedLanguages</span><span>?</span><span>: </span><span class="type-intrinsic">string</span>[]</span>
<div class="details collapse" id="details-3911">
<div class="comment"><p>An array of language identifiers that are supported by this
controller. Any language identifier from <a href="#languages.getLanguages">getLanguages</a>
is possible. When falsy all languages are supported.</p>
<p>Samples:</p>
<pre class="shiki" data-lang="js" shiki-themes dark-plus light-plus" style="--shiki-dark:#D4D4D4;--shiki-light:#000000;--shiki-dark-bg:#1E1E1E;--shiki-light-bg:#FFFFFF" tabindex="0"><code><span class="line"><span style="--shiki-dark:#6A9955;--shiki-light:#008000">// support JavaScript and TypeScript</span></span>
<span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">myController</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">supportedLanguages</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> = [</span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">'javascript'</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">, </span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">'typescript'</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">];</span></span>
<span class="line"></span>
<span class="line"><span style="--shiki-dark:#6A9955;--shiki-light:#008000">// support all languages</span></span>

## <a name="NotebookController"></a><span class="code-item" id=3908>NotebookController</span> (cont. 8)

<span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">myController</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">supportedLanguages</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> = </span><span style="--shiki-dark:#569CD6;--shiki-light:#0000FF">undefined</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">; </span><span style="--shiki-dark:#6A9955;--shiki-light:#008000">// falsy</span></span>
<span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">myController</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">supportedLanguages</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> = []; </span><span style="--shiki-dark:#6A9955;--shiki-light:#008000">// falsy</span></span>
<span class="line"></span></code></pre>
</div>
</div>

<a name="NotebookController.supportsExecutionOrder"></a><span class="ts" id=3915 data-target="#details-3915" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">supportsExecutionOrder</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-3915">
<div class="comment"><p>Whether this controller supports execution order so that the
editor can render placeholders for them.</p>
</div>
</div>

#### Methods
