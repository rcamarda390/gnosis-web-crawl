---
title: "Code Suggestions: Response time"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/repository/code_suggestions
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Code Suggestions: Response time."
relates_to: ["gitlab-user-project-repository-code-suggestions", "gitlab-user-project-repository-code-suggestions-2", "gitlab-user-project-repository-code-suggestions-4"]
---

# Code Suggestions

> Source: https://docs.gitlab.com/user/project/repository/code_suggestions · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Code Suggestions: Response time.

## Response time

Code Suggestions is powered by a generative AI model.

- For code completion, suggestions are usually low latency and take less than one second.
- For code generation, algorithms or large code blocks might take more than five seconds to generate.

Your personal access token enables a secure API connection to GitLab.com or to your GitLab instance.
This API connection securely transmits a context window from your IDE/editor to the [GitLab AI Gateway](https://gitlab.com/gitlab-org/modelops/applied-ml/code-suggestions/ai-assist), a GitLab hosted service. The gateway calls the large language model APIs, and then the generated suggestion is transmitted back to your IDE/editor.

## Streaming

Code generation responses stream in VS Code, JetBrains IDEs, Visual Studio, and Eclipse,
so generated code appears sooner.
In Neovim, streaming requires the experimental [ghost text feature](../../../../editor_extensions/neovim/setup.md#configure-the-extension).

Streaming is not enabled for code completion.

## Prompt caching

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/535651) in GitLab 18.0.

{{< /history >}}

Prompt caching is enabled by default on all Fireworks-hosted models to improve
Code Suggestions latency.

When prompt caching is enabled, code completion prompt data is temporarily stored
in memory by the model vendor.

Prompt caching significantly improves latency by avoiding the re-processing of
cached prompt and input data. The cached data is never logged to any persistent storage.

You can [turn off prompt caching](../../../gitlab_duo/data_usage.md#turn-off-prompt-caching):

- On GitLab.com: For a top-level group.
- On GitLab Self-Managed: For an instance.

This setting applies to all GitLab Duo Agent Platform features.

## Direct and indirect connections

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/462791) in GitLab 17.2 [with a feature flag](../../../../administration/feature_flags/_index.md) named `code_suggestions_direct_access`. Disabled by default.
- [Changed](https://gitlab.com/gitlab-org/gitlab/-/issues/598417) direct connections to use the AI Gateway `/v4/code/suggestions` endpoint in GitLab 19.5.

{{< /history >}}

By default, code completion requests are sent from the IDE directly to the AI Gateway to minimize the latency.
For this direct connection to work, the IDE must be able to connect to `https://cloud.gitlab.com:443`. If this is not
possible (for example, because of network restrictions), you can disable direct connections for all users. If you do this,
code completion requests are sent indirectly through the GitLab Self-Managed instance, which in turn sends the requests
to the AI Gateway. This might result in your requests having higher latency.

Editor extensions use the GitLab Language Server to communicate with the AI Gateway for code suggestions.

The Language Server sends direct connection requests to the AI Gateway `/v4/code/suggestions` endpoint.
If the AI Gateway rejects a direct connection request, the Language Server automatically falls back
to indirect connections, which have higher latency.

> [!warning]
> Older versions of the Language Server use the v2 endpoint, which was deprecated in GitLab 19.5
> and is planned for removal in GitLab 21.0.
> Update your editor extensions to the latest versions before GitLab 21.0.
> For more information, see [issue 605661](https://gitlab.com/gitlab-org/gitlab/-/issues/605661).

#### Configure direct or indirect connections

Prerequisites:

- You must be an administrator for the GitLab Self-Managed instance.

{{< tabs >}}

{{< tab title="In 17.4 and later" >}}
