---
title: "VS Code API: <a name=\"EnvironmentVariableMutatorOptions\"></a><span class=\"code-item\" id=3097>EnvironmentVariableMutatorO"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"EnvironmentVariableMutatorOptions\"></a><span class=\"code-item\" id=3097>EnvironmentVariableMutatorO."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-285.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-287.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="EnvironmentVariableMutatorOptions"></a><span class="code-item" id=3097>EnvironmentVariableMutatorO.

## <a name="EnvironmentVariableMutatorOptions"></a><span class="code-item" id=3097>EnvironmentVariableMutatorOptions</span>

<div class="comment"><p>Options applied to the mutator.</p>
</div>

#### Properties

<a name="EnvironmentVariableMutatorOptions.applyAtProcessCreation"></a><span class="ts" id=3098 data-target="#details-3098" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">applyAtProcessCreation</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-3098">
<div class="comment"><p>Apply to the environment just before the process is created. Defaults to false.</p>
</div>
</div>

<a name="EnvironmentVariableMutatorOptions.applyAtShellIntegration"></a><span class="ts" id=3099 data-target="#details-3099" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">applyAtShellIntegration</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-3099">
<div class="comment"><p>Apply to the environment in the shell integration script. Note that this <em>will not</em> apply
the mutator if shell integration is disabled or not working for some reason. Defaults to
false.</p>
</div>
</div>

## <a name="EnvironmentVariableMutatorType"></a><span class="code-item" id=3093>EnvironmentVariableMutatorType</span>

<div class="comment"><p>A type of mutation that can be applied to an environment variable.</p>
</div>

#### Enumeration Members

<a name="EnvironmentVariableMutatorType.Replace"></a><span class="ts" id=3094 data-target="#details-3094" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Replace</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-3094">
<div class="comment"><p>Replace the variable&#39;s existing value.</p>
</div>
</div>

<a name="EnvironmentVariableMutatorType.Append"></a><span class="ts" id=3095 data-target="#details-3095" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Append</span><span>: </span><span class="type-literal">2</span></span>
<div class="details collapse" id="details-3095">
<div class="comment"><p>Append to the end of the variable&#39;s existing value.</p>
</div>
</div>

<a name="EnvironmentVariableMutatorType.Prepend"></a><span class="ts" id=3096 data-target="#details-3096" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Prepend</span><span>: </span><span class="type-literal">3</span></span>
<div class="details collapse" id="details-3096">
<div class="comment"><p>Prepend to the start of the variable&#39;s existing value.</p>
</div>
</div>

## <a name="EnvironmentVariableScope"></a><span class="code-item" id=3177>EnvironmentVariableScope</span>

<div class="comment"><p>The scope object to which the environment variable collection applies.</p>
</div>

#### Properties

<a name="EnvironmentVariableScope.workspaceFolder"></a><span class="ts" id=3178 data-target="#details-3178" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">workspaceFolder</span><span>?</span><span>: </span><a class="type-ref" href="#WorkspaceFolder">WorkspaceFolder</a></span>
<div class="details collapse" id="details-3178">
<div class="comment"><p>Any specific workspace folder to get collection for.</p>
</div>
</div>
