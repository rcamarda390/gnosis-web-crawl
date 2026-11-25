---
title: "Customize the Container Tools extension: up object properties"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/containers/reference.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Customize the Container Tools extension: up object properties."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-reference.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-reference-5.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-reference-7.md
---

# Customize the Container Tools extension

> Source: https://code.visualstudio.com/docs/containers/reference.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Customize the Container Tools extension: up object properties.

## up object properties

| Property | Description | CLI Equivalent | Default |
| --- | --- | --- | --- |
| detached | Whether or not to run detached. | -d | true |
| build | Whether or not to build before running. | --build | true |
| scale | Number of instances of each service to run. This is a list of key-value pairs. | --scale SERVICE=NUM |
| services | A subset of the services to start. Cannot be combined with profiles. | [SERVICE...] | (all) |
| profiles | A subset of the profiles to start. Cannot be combined with services. | --profile <profile> | (all) |
| customOptions | Any extra parameters to add after the up argument. No attempt is made to resolve conflicts with other options or validate this option. | (any) |

## down object properties

| Property | Description | CLI Equivalent | Default |
| --- | --- | --- | --- |
| removeImages | Whether to remove images, and which. all will remove all images used by any service, local will remove only images without a custom tag. Leaving this unset will remove no images. | --rmi |
| removeVolumes | Whether or not to remove named volumes. | -v | false |
| customOptions | Any extra parameters to add after the down argument. No attempt is made to resolve conflicts with other options or validate this option. | (any) |

## Command customization

The Container Tools extension executes a number of Docker CLI commands when you perform various operations, such as to build images, run containers, attach to containers, and view container logs. Some of these commands have a large number of optional arguments, often used in very specific scenarios. As an alternative to the above Visual Studio Code tasks, several commands can be customized when tasks are not in use.

For example, the tokens ${serviceList} and ${profileList} in the Compose Up command allows for easily starting a subset of the services within your Docker Compose YAML file(s).

For each of these customizable Docker commands, a configuration setting is available to set the template of what to execute. Alternatively, you can define multiple templates, optionally with a regular expression, which when matched, hints the context in which a template should be used. The templates support some tokens similar to launch.json and tasks.json, for example, ${workspaceFolder}.

## Settings JSON schema

You have two options for configuring each of the templates (listed below). The first option is a single template that overrides the default behavior:

```json
{
    "containers.commands.build": "docker build --rm -f \"${dockerfile}\" -t ${tag} \"${context}\""
}
```

The second option is multiple templates that will be chosen based on the match regular expression, as well as user input.

For example, three templates are shown in the following example:

```json
{
    "containers.commands.build": [
        {
            "label": "Default build command",
            "template": "docker build --rm -f \"${dockerfile}\" -t ${tag} \"${context}\""
        },
        {
            "label": "Alpine-specific build command",
            "template": "docker build -p 1234:1234 -f \"${dockerfile}\" -t ${tag} \"${context}\"",
            "match": "alpine"
        }
    ]
}
```

## Selection behavior

The command template chosen to execute is selected based on the following rules:

1. If no setting is configured, the default command template is chosen.
1. If only a single template is configured (the first example above), that template is chosen.
1. If multiple templates are configured:
    1. Constrained templates are checked. A constrained template has match. The match regular expression is compared against contextual hints--for example, image name, container name, etc.
    1. If multiple constrained templates apply, the user will be prompted to choose. If only one applies, the user will not be prompted.
    1. If there are no applicable constrained templates, unconstrained templates are checked. An unconstrained template does not have match, and is therefore always applicable.
    1. If multiple unconstrained templates apply, the user will be prompted to choose. If only one applies, the user will not be prompted.
