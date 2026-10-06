---
title: "GitLab Flavored Markdown (GLFM): Include limits"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/markdown
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab Flavored Markdown (GLFM): Include limits."
relates_to: ["gitlab-user-markdown", "gitlab-user-markdown-21", "gitlab-user-markdown-23"]
---

# GitLab Flavored Markdown (GLFM)

> Source: https://docs.gitlab.com/user/markdown · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab Flavored Markdown (GLFM): Include limits.

## Include limits

To guarantee good system performance and prevent malicious documents from causing problems, GitLab
enforces a maximum limit on the number of include directives processed in a document.
By default, a document can have up to 32 include directives.

To customize the number of processed include directives, administrators can change the
`asciidoc_max_includes` application setting with the
[application settings API](../api/settings.md#available-settings).

## Use includes from external URLs

To use includes from separate wiki pages or external URLs, administrators can enable the
`wiki_asciidoc_allow_uri_includes`
[application setting](../administration/wikis/_index.md#allow-uri-includes-for-asciidoc).

```markdown
<!-- define application setting wiki_asciidoc_allow_uri_includes to true to allow content to be read from URI -->
::include{file=https://example.org/installation.md}
```

## Use includes in code blocks

You can use the `::include` directive inside code blocks to add content from files in your repository.
For example, if your repository contains a file `javascript_code.js`:

```javascript
const s = "JavaScript syntax highlighting";
alert(s);
```

You can include it in your Markdown file:

````markdown
Our script contains:

```javascript
::include{file=javascript_code.js}
```
````

When rendered, the example looks similar to:

> Our script contains:
>
> ```javascript
> const s = "JavaScript syntax highlighting";
> alert(s);
> ```

## Placeholders

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/14389) in GitLab 18.2 [with a feature flag](../administration/feature_flags/_index.md) named `markdown_placeholders`. Disabled by default.

{{< /history >}}

> [!flag]
> The availability of this feature is controlled by a feature flag.
> For more information, see the history.
> This feature is available for testing, but not ready for production use.

Placeholders can be used to display certain types of changeable data, such as a project's title
or latest tag. They are filled in each time the Markdown is rendered.

The syntax is `%{PLACEHOLDER}`.

## Placeholders (cont. 1)

| Placeholder               | Example value       | Description |
|---------------------------|---------------------|-------------|
| `%{gitlab_server}`        | `gitlab.com`        | Server of a project |
| `%{gitlab_pages_domain}`  | `pages.gitlab.com`  | Domain hosting GitLab Pages |
| `%{project_path}`         | `gitlab-org/gitlab` | Path of a project including the parent groups |
| `%{project_name}`         | `gitlab`            | Name of a project |
| `%{project_id}`           | `278964`            | Database ID associated with a project |
| `%{project_namespace}`    | `gitlab-org`        | Project namespace of a project |
| `%{project_title}`        | `GitLab`            | Title of a project |
| `%{group_name}`           | `gitlab-org`        | Group of a project |
| `%{default_branch}`       | `main`              | Default branch name configured for a project's repository |
| `%{current_ref}`          | `feature-branch`    | Current ref (branch, tag, or commit SHA) being viewed |
| `%{commit_sha}`           | `ad10e011ce65492322037633ebc054efde37b143` | ID of the most recent commit to the default branch of a project's repository |
| `%{latest_tag}`           | `v17.10.7-ee`       | Latest tag added to the project's repository |
| `%{merge_request_iid}`    | `57`                | Project-level IID of a merge request URL. Available only after the merge request is created. |
