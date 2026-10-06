---
title: "GitLab Flavored Markdown (GLFM): Limits"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/markdown
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab Flavored Markdown (GLFM): Limits."
relates_to: ["gitlab-user-markdown", "gitlab-user-markdown-16", "gitlab-user-markdown-18"]
---

# GitLab Flavored Markdown (GLFM)

> Source: https://docs.gitlab.com/user/markdown · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab Flavored Markdown (GLFM): Limits.

## Limits

GitLab does not embed:

- Ranges of more than 100 lines, or ranges that end after line 5000.
- Ranges that start after the last line of the file.
- Binary files, files larger than 10 MB, and files stored in [Git LFS](../topics/git/lfs/_index.md).
- More than 10 embeds in a single Markdown document.

If a range ends after the last line of the file, GitLab still embeds it, and the embed stops at the
last line.

## Cross-project permalinks

A permalink to a different project is embedded only for users who can view the code in that project.
Other users see the permalink instead, so you and the readers of your comment might not see the same
content.

## Email notifications

GitLab embeds code in an email notification only when diff previews are turned on for both of the following:

- The project or group the notification comes from.
- The project the permalink points to.

GitLab never embeds code in Service Desk emails. In these situations, the email shows the permalink
instead. You can turn off diff previews for a
[project](project/settings/_index.md#turn-off-diff-previews-in-project-email-notifications) or for
[all projects in a group](group/manage.md#disable-diff-previews-in-email-notifications).

## Diagrams and flowcharts

You can generate diagrams from text by using:

- [Mermaid](https://mermaidjs.github.io/)
- [PlantUML](https://plantuml.com)
- [Kroki](https://kroki.io) to create a wide variety of diagrams.

In wikis, you can also add and edit diagrams created with the [diagrams.net editor](project/wiki/markdown.md#diagramsnet-editor).

## Mermaid

{{< history >}}

- Support for `treeView-beta` diagrams [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/612879) in GitLab 19.4.

{{< /history >}}

Visit the [official page](https://mermaidjs.github.io/) for more details. The
[Mermaid Live Editor](https://mermaid.live/edit) helps you
learn Mermaid and debug issues in your Mermaid code. Use it to identify and resolve
issues in your diagrams.

GitLab supports Mermaid version 11.

To generate a diagram or flowchart, write your text inside the `mermaid` block:

````markdown
```mermaid
graph TD
    accTitle: Basic Mermaid diagram example
    accDescr: Simple flowchart showing nodes A, B, C, and D with connections between them.

  A-->B;
  A-->C;
  B-->D;
  C-->D;
```
````

> [!note]
> On GitLab Self-Managed, if you configured a `Cross-Origin-Resource-Policy` header with
> `same-site` or `same-origin`, Mermaid diagrams silently fail to render. To resolve this, use
> `cross-origin` instead. For more information, see
> [`Cross-Origin-Resource-Policy` header and Mermaid diagrams](https://docs.gitlab.com/omnibus/settings/nginx/#cross-origin-resource-policy-header-and-mermaid-diagrams).

When rendered, the example looks similar to:

```mermaid
graph TD
    accTitle: Basic Mermaid diagram example
    accDescr: Simple flowchart showing nodes A, B, C, and D with connections between them.

  A-->B;
  A-->C;
  B-->D;
  C-->D;
```

You can also include subgraphs:

````markdown
```mermaid
graph TB
    accTitle: Mermaid diagram with subgraphs
    accDescr: Flowchart showing main graph with two subgraphs containing nodes and decision flows.

  SubGraph1 --> SubGraph1Flow

  subgraph "SubGraph 1 Flow"
    SubGraph1Flow(SubNode 1)
    SubGraph1Flow -- Choice1 --> DoChoice1
    SubGraph1Flow -- Choice2 --> DoChoice2
  end

  subgraph "Main Graph"
    Node1[Node 1] --> Node2[Node 2]
    Node2 --> SubGraph1[Jump to SubGraph1]
    SubGraph1 --> FinalThing[Final Thing]
  end
```
````

When rendered, the example looks similar to:
