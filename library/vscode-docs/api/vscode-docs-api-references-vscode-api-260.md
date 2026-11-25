---
title: "VS Code API: <a name=\"DocumentFilter\"></a><span class=\"code-item\" id=582>DocumentFilter</span> (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"DocumentFilter\"></a><span class=\"code-item\" id=582>DocumentFilter</span> (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-259.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-261.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DocumentFilter"></a><span class="code-item" id=582>DocumentFilter</span> (cont. 2).

## <a name="DocumentFilter"></a><span class="code-item" id=582>DocumentFilter</span> (cont. 2)

<a name="DocumentFilter.notebookType"></a><span class="ts" id=584 data-target="#details-584" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">notebookType</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-584">
<div class="comment"><p>The <a href="#NotebookDocument.notebookType">type</a> of a notebook, like <code>jupyter-notebook</code>. This allows
to narrow down on the type of a notebook that a <a href="#NotebookCell.document">cell document</a> belongs to.</p>
<p><em>Note</em> that setting the <code>notebookType</code>-property changes how <code>scheme</code> and <code>pattern</code> are interpreted. When set
they are evaluated against the <a href="#NotebookDocument.uri">notebook uri</a>, not the document uri.</p>
<p><strong>Example</strong></p>

## <a name="DocumentFilter"></a><span class="code-item" id=582>DocumentFilter</span> (cont. 3)

<pre class="shiki" data-lang="ts" shiki-themes dark-plus light-plus" style="--shiki-dark:#D4D4D4;--shiki-light:#000000;--shiki-dark-bg:#1E1E1E;--shiki-light-bg:#FFFFFF" tabindex="0"><code><span class="line"><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">{ </span><span style="--shiki-dark:#C8C8C8;--shiki-light:#000000">language</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">: </span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">'python'</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">, </span><span style="--shiki-dark:#C8C8C8;--shiki-light:#000000">notebookType</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">: </span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">'jupyter-notebook'</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">, </span><span style="--shiki-dark:#C8C8C8;--shiki-light:#000000">scheme</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">: </span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">'untitled'</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> }</span></span></code></pre>
</div>
</div>

<a name="DocumentFilter.pattern"></a><span class="ts" id=586 data-target="#details-586" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">pattern</span><span>?</span><span>: </span><a class="type-ref" href="#GlobPattern">GlobPattern</a></span>
<div class="details collapse" id="details-586">
<div class="comment"><p>A <a href="#GlobPattern">glob pattern</a> that is matched on the absolute path of the document. Use a <a href="#RelativePattern">relative pattern</a>
to filter documents to a <a href="#WorkspaceFolder">workspace folder</a>.</p>
</div>
</div>

## <a name="DocumentFilter"></a><span class="code-item" id=582>DocumentFilter</span> (cont. 4)

<a name="DocumentFilter.scheme"></a><span class="ts" id=585 data-target="#details-585" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">scheme</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-585">
<div class="comment"><p>A Uri <a href="#Uri.scheme">scheme</a>, like <code>file</code> or <code>untitled</code>.</p>
</div>
</div>

## <a name="DocumentFormattingEditProvider"></a><span class="code-item" id=1159>DocumentFormattingEditProvider</span>

<div class="comment"><p>The document formatting provider interface defines the contract between extensions and
the formatting-feature.</p>
</div>

#### Methods
