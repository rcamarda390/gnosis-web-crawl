---
title: "GitLab Flavored Markdown (GLFM): Mermaid"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/markdown
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Flavored Markdown (GLFM): Mermaid."
relates_to:
  - by-subject/gitlab/user/gitlab-user-markdown.md
  - by-subject/gitlab/user/gitlab-user-markdown-17.md
  - by-subject/gitlab/user/gitlab-user-markdown-19.md
---

# GitLab Flavored Markdown (GLFM)

> Source: https://docs.gitlab.com/user/markdown · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Flavored Markdown (GLFM): Mermaid.

## Mermaid

- Support for treeView-beta diagrams [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/612879) in GitLab 19.4.

Visit the [official page](https://mermaidjs.github.io/) for more details. The
[Mermaid Live Editor](https://mermaid.live/edit) helps you
learn Mermaid and debug issues in your Mermaid code. Use it to identify and resolve
issues in your diagrams.

GitLab supports Mermaid version 12.

To generate a diagram or flowchart, write your text inside the mermaid block:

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
> On GitLab Self-Managed, if you configured a Cross-Origin-Resource-Policy header with
> same-site or same-origin, Mermaid diagrams silently fail to render. To resolve this, use
> cross-origin instead. For more information, see
> [Cross-Origin-Resource-Policy header and Mermaid diagrams](https://docs.gitlab.com/omnibus/settings/nginx/#cross-origin-resource-policy-header-and-mermaid-diagrams).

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

## Mermaid (cont. 1)

```mermaid
graph TB
    accTitle: Mermaid diagram with subgraphs rendered
    accDescr: Flowchart showing main graph with two subgraphs containing nodes and decision flows as rendered.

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

To render a file or directory tree, use a treeView-beta diagram.
Indentation defines the hierarchy, and a trailing / marks a directory:

````markdown
```mermaid
treeView-beta
    accTitle: Mermaid file tree diagram
    accDescr: A file tree with a project directory containing a src directory, index.js, package.json, and a README file.
    my-project/
        src/
            index.js
        package.json
        README.md
```
````

When rendered, the example looks similar to:

```mermaid
treeView-beta
    accTitle: Mermaid file tree diagram
    accDescr: A file tree with a project directory containing a src directory, index.js, package.json, and a README file.
    my-project/
        src/
            index.js
        package.json
        README.md
```

## PlantUML

PlantUML integration is enabled on GitLab.com. To make PlantUML available in GitLab Self-Managed
installation of GitLab, a GitLab administrator [must enable it](https://docs.gitlab.com/administration/integration/plantuml.md).

After you enable PlantUML, diagram delimiters @startuml/@enduml aren't required, as these
are replaced by the plantuml block. For example:

````markdown
```plantuml
Bob -> Alice : hello
Alice -> Bob : hi
```
````

You can include or embed a PlantUML diagram from separate files in the repository using
the ::include directive.
For more information, see [include diagram files](https://docs.gitlab.com/administration/integration/plantuml.md#include-diagram-files).

## Kroki

To make Kroki available in GitLab, a GitLab administrator must enable it.
For more information, see the [Kroki integration](https://docs.gitlab.com/administration/integration/kroki.md) page.
