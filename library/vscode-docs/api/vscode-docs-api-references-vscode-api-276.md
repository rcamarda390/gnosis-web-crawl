---
title: "VS Code API: <a name=\"DocumentSemanticTokensProvider\"></a><span class=\"code-item\" id=1136>DocumentSemanticTokensProvider"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"DocumentSemanticTokensProvider\"></a><span class=\"code-item\" id=1136>DocumentSemanticTokensProvider."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-275.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-277.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DocumentSemanticTokensProvider"></a><span class="code-item" id=1136>DocumentSemanticTokensProvider.

## <a name="DocumentSemanticTokensProvider"></a><span class="code-item" id=1136>DocumentSemanticTokensProvider</span> (cont. 2)

<p>Here is an example for encoding a file with 3 tokens in a uint32 array:</p>
<pre class="shiki" data-lang="text" shiki-themes dark-plus light-plus" style="--shiki-dark:#D4D4D4;--shiki-light:#000000;--shiki-dark-bg:#1E1E1E;--shiki-light-bg:#FFFFFF" tabindex="0"><code><span class="line"><span>   { line: 2, startChar:  5, length: 3, tokenType: "property",  tokenModifiers: ["private", "static"] },</span></span>
<span class="line"><span>   { line: 2, startChar: 10, length: 4, tokenType: "type",      tokenModifiers: [] },</span></span>
<span class="line"><span>   { line: 5, startChar:  2, length: 7, tokenType: "class",     tokenModifiers: [] }</span></span></code></pre>
<ol>
<li>First of all, a legend must be devised. This legend must be provided up-front and capture all possible token types.
For this example, we will choose the following legend which must be passed in when registering the provider:</li>
</ol>
<pre class="shiki" data-lang="text" shiki-themes dark-plus light-plus" style="--shiki-dark:#D4D4D4;--shiki-light:#000000;--shiki-dark-bg:#1E1E1E;--shiki-light-bg:#FFFFFF" tabindex="0"><code><span class="line"><span>   tokenTypes: ['property', 'type', 'class'],</span></span>
<span class="line"><span>   tokenModifiers: ['private', 'static']</span></span></code></pre>
<ol start="2">
<li>The first transformation step is to encode <code>tokenType</code> and <code>tokenModifiers</code> as integers using the legend. Token types are looked
up by index, so a <code>tokenType</code> value of <code>1</code> means <code>tokenTypes[1]</code>. Multiple token modifiers can be set by using bit flags,
so a <code>tokenModifier</code> value of <code>3</code> is first viewed as binary <code>0b00000011</code>, which means <code>[tokenModifiers[0], tokenModifiers[1] ]</code> because
bits 0 and 1 are set. Using this legend, the tokens now are:</li>
</ol>

## <a name="DocumentSemanticTokensProvider"></a><span class="code-item" id=1136>DocumentSemanticTokensProvider</span> (cont. 3)

<pre class="shiki" data-lang="text" shiki-themes dark-plus light-plus" style="--shiki-dark:#D4D4D4;--shiki-light:#000000;--shiki-dark-bg:#1E1E1E;--shiki-light-bg:#FFFFFF" tabindex="0"><code><span class="line"><span>   { line: 2, startChar:  5, length: 3, tokenType: 0, tokenModifiers: 3 },</span></span>
<span class="line"><span>   { line: 2, startChar: 10, length: 4, tokenType: 1, tokenModifiers: 0 },</span></span>
<span class="line"><span>   { line: 5, startChar:  2, length: 7, tokenType: 2, tokenModifiers: 0 }</span></span></code></pre>
<ol start="3">
<li>The next step is to represent each token relative to the previous token in the file. In this case, the second token
is on the same line as the first token, so the <code>startChar</code> of the second token is made relative to the <code>startChar</code>
of the first token, so it will be <code>10 - 5</code>. The third token is on a different line than the second token, so the
<code>startChar</code> of the third token will not be altered:</li>
</ol>
<pre class="shiki" data-lang="text" shiki-themes dark-plus light-plus" style="--shiki-dark:#D4D4D4;--shiki-light:#000000;--shiki-dark-bg:#1E1E1E;--shiki-light-bg:#FFFFFF" tabindex="0"><code><span class="line"><span>   { deltaLine: 2, deltaStartChar: 5, length: 3, tokenType: 0, tokenModifiers: 3 },</span></span>
<span class="line"><span>   { deltaLine: 0, deltaStartChar: 5, length: 4, tokenType: 1, tokenModifiers: 0 },</span></span>
<span class="line"><span>   { deltaLine: 3, deltaStartChar: 2, length: 7, tokenType: 2, tokenModifiers: 0 }</span></span></code></pre>
<ol start="4">
<li>Finally, the last step is to inline each of the 5 fields for a token in a single array, which is a memory friendly representation:</li>
</ol>
