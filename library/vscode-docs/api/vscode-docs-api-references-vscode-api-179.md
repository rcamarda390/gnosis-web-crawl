---
title: "VS Code API: <a name=\"Comment\"></a><span class=\"code-item\" id=4332>Comment</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"Comment\"></a><span class=\"code-item\" id=4332>Comment</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-178.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-180.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="Comment"></a><span class="code-item" id=4332>Comment</span> (cont. 1).

## <a name="Comment"></a><span class="code-item" id=4332>Comment</span> (cont. 1)

<a name="Comment.contextValue"></a><span class="ts" id=4336 data-target="#details-4336" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">contextValue</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4336">
<div class="comment"><p>Context value of the comment. This can be used to contribute comment specific actions.
For example, a comment is given a context value as <code>editable</code>. When contributing actions to <code>comments/comment/title</code>
using <code>menus</code> extension point, you can specify context value for key <code>comment</code> in <code>when</code> expression like <code>comment == editable</code>.</p>
<pre class="shiki" data-lang="json" shiki-themes dark-plus light-plus" style="--shiki-dark:#D4D4D4;--shiki-light:#000000;--shiki-dark-bg:#1E1E1E;--shiki-light-bg:#FFFFFF" tabindex="0"><code><span class="line"><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">    "contributes"</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">: {</span></span>
<span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#0451A5">        "menus"</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">: {</span></span>
<span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#0451A5">            "comments/comment/title"</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">: [</span></span>
<span class="line"><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">                {</span></span>
<span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#0451A5">                    "command"</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">: </span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">"extension.deleteComment"</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">,</span></span>

## <a name="Comment"></a><span class="code-item" id=4332>Comment</span> (cont. 2)

<span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#0451A5">                    "when"</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">: </span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">"comment == editable"</span></span>
<span class="line"><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">                }</span></span>
<span class="line"><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">            ]</span></span>
<span class="line"><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">        }</span></span>
<span class="line"><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">    }</span></span></code></pre>
<p>This will show action <code>extension.deleteComment</code> only for comments with <code>contextValue</code> is <code>editable</code>.</p>
</div>
</div>

<a name="Comment.label"></a><span class="ts" id=4338 data-target="#details-4338" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">label</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4338">
<div class="comment"><p>Optional label describing the <a href="#Comment">Comment</a>
Label will be rendered next to authorName if exists.</p>
</div>
</div>

<a name="Comment.mode"></a><span class="ts" id=4334 data-target="#details-4334" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">mode</span><span>: </span><a class="type-ref" href="#CommentMode">CommentMode</a></span>
<div class="details collapse" id="details-4334">
<div class="comment"><p><a href="#CommentMode">Comment mode</a> of the comment</p>
</div>
</div>
