---
title: "VS Code API: <a name=\"CommentThread\"></a><span class=\"code-item\" id=4313>CommentThread</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"CommentThread\"></a><span class=\"code-item\" id=4313>CommentThread</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-184.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-186.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="CommentThread"></a><span class="code-item" id=4313>CommentThread</span> (cont. 1).

## <a name="CommentThread"></a><span class="code-item" id=4313>CommentThread</span> (cont. 1)

<a name="CommentThread.contextValue"></a><span class="ts" id=4319 data-target="#details-4319" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">contextValue</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4319">
<div class="comment"><p>Context value of the comment thread. This can be used to contribute thread specific actions.
For example, a comment thread is given a context value as <code>editable</code>. When contributing actions to <code>comments/commentThread/title</code>
using <code>menus</code> extension point, you can specify context value for key <code>commentThread</code> in <code>when</code> expression like <code>commentThread == editable</code>.</p>
<pre class="shiki" data-lang="json" shiki-themes dark-plus light-plus" style="--shiki-dark:#D4D4D4;--shiki-light:#000000;--shiki-dark-bg:#1E1E1E;--shiki-light-bg:#FFFFFF" tabindex="0"><code><span class="line"><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">"contributes"</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">: {</span></span>
<span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#0451A5">  "menus"</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">: {</span></span>
<span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#0451A5">    "comments/commentThread/title"</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">: [</span></span>
<span class="line"><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">      {</span></span>
<span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#0451A5">        "command"</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">: </span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">"extension.deleteCommentThread"</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">,</span></span>

## <a name="CommentThread"></a><span class="code-item" id=4313>CommentThread</span> (cont. 2)

<span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#0451A5">        "when"</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">: </span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">"commentThread == editable"</span></span>
<span class="line"><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">      }</span></span>
<span class="line"><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">    ]</span></span>
<span class="line"><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">  }</span></span>
<span class="line"><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">}</span></span></code></pre>
<p>This will show action <code>extension.deleteCommentThread</code> only for comment threads with <code>contextValue</code> is <code>editable</code>.</p>
</div>
</div>

<a name="CommentThread.label"></a><span class="ts" id=4320 data-target="#details-4320" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">label</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4320">
<div class="comment"><p>The optional human-readable label describing the <a href="#CommentThread">Comment Thread</a></p>
</div>
</div>

<a name="CommentThread.range"></a><span class="ts" id=4315 data-target="#details-4315" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a></span>
<div class="details collapse" id="details-4315">
<div class="comment"><p>The range the comment thread is located within the document. The thread icon will be shown
at the last line of the range. When set to undefined, the comment will be associated with the
file, and not a specific range.</p>
</div>
</div>
