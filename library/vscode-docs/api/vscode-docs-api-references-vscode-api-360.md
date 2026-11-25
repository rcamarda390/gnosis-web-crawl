---
title: "VS Code API: <a name=\"LanguageConfiguration\"></a><span class=\"code-item\" id=1674>LanguageConfiguration</span> (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"LanguageConfiguration\"></a><span class=\"code-item\" id=1674>LanguageConfiguration</span> (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-359.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-361.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="LanguageConfiguration"></a><span class="code-item" id=1674>LanguageConfiguration</span> (cont. 2).

## <a name="LanguageConfiguration"></a><span class="code-item" id=1674>LanguageConfiguration</span> (cont. 2)

<a name="LanguageConfiguration.autoClosingPairs"></a><span class="ts" id=1680 data-target="#details-1680" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">autoClosingPairs</span><span>?</span><span>: </span><a class="type-ref" href="#AutoClosingPair">AutoClosingPair</a>[]</span>
<div class="details collapse" id="details-1680">
<div class="comment"><p>The language&#39;s auto closing pairs.</p>
</div>
</div>

<a name="LanguageConfiguration.brackets"></a><span class="ts" id=1676 data-target="#details-1676" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">brackets</span><span>?</span><span>: </span><a class="type-ref" href="#CharacterPair">CharacterPair</a>[]</span>
<div class="details collapse" id="details-1676">
<div class="comment"><p>The language&#39;s brackets.
This configuration implicitly affects pressing Enter around these brackets.</p>
</div>
</div>

<a name="LanguageConfiguration.comments"></a><span class="ts" id=1675 data-target="#details-1675" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">comments</span><span>?</span><span>: </span><a class="type-ref" href="#CommentRule">CommentRule</a></span>
<div class="details collapse" id="details-1675">
<div class="comment"><p>The language&#39;s comment settings.</p>
</div>
</div>

<a name="LanguageConfiguration.indentationRules"></a><span class="ts" id=1678 data-target="#details-1678" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">indentationRules</span><span>?</span><span>: </span><a class="type-ref" href="#IndentationRule">IndentationRule</a></span>
<div class="details collapse" id="details-1678">
<div class="comment"><p>The language&#39;s indentation settings.</p>
</div>
</div>

## <a name="LanguageConfiguration"></a><span class="code-item" id=1674>LanguageConfiguration</span> (cont. 3)

<a name="LanguageConfiguration.onEnterRules"></a><span class="ts" id=1679 data-target="#details-1679" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onEnterRules</span><span>?</span><span>: </span><a class="type-ref" href="#OnEnterRule">OnEnterRule</a>[]</span>
<div class="details collapse" id="details-1679">
<div class="comment"><p>The language&#39;s rules to be evaluated when pressing Enter.</p>
</div>
</div>

<a name="LanguageConfiguration.wordPattern"></a><span class="ts" id=1677 data-target="#details-1677" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">wordPattern</span><span>?</span><span>: </span><span class="type-ref-ts">RegExp</span></span>
<div class="details collapse" id="details-1677">
<div class="comment"><p>The language&#39;s word definition.
If the language supports Unicode identifiers (e.g. JavaScript), it is preferable
to provide a word definition that uses exclusion of known separators.
e.g.: A regex that matches anything except known separators (and dot is allowed to occur in a floating point number):</p>
<pre class="shiki" data-lang="text" shiki-themes dark-plus light-plus" style="--shiki-dark:#D4D4D4;--shiki-light:#000000;--shiki-dark-bg:#1E1E1E;--shiki-light-bg:#FFFFFF" tabindex="0"><code><span class="line"><span>/(-?\d*\.\d\w*)|([^\`\~\!\\#\%\^\&#x26;\*\(\)\-\=\+\[\{\]\}\\\|\;\:\'\"\,\.\&#x3C;\>/\?\s]+)/g</span></span></code></pre>
</div>
</div>
