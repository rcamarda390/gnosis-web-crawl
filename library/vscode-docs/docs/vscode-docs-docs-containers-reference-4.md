---
title: "Customize the Container Tools extension: Run task reference"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/containers/reference.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Customize the Container Tools extension: Run task reference."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-reference.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-reference-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-reference-5.md
---

# Customize the Container Tools extension

> Source: https://code.visualstudio.com/docs/containers/reference.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Customize the Container Tools extension: Run task reference.

## Run task reference

Here are all properties available for configuring docker-run task. All properties are optional unless indicated otherwise.

| Property | Description |
| --- | --- |
| dockerRun | Options for controlling the docker run command executed (see below). <br/> Required unless platform is set. |
| platform | Determines the platform: .NET (netcore) or Node.js (node) and default settings for docker run command. |
| node | For Node.js projects, this controls various options (see below). |
| python | For Python projects, this controls various options (see below). |
| netCore | For .NET projects, this controls various options (see below). |

## dockerRun object properties

| Property | Description | CLI Equivalent |
| --- | --- | --- |
| image | The name (tag) of the image to run. <br/> Required unless inferred from the platform. | IMAGE |
| command | The command to run upon starting the container. <br/> Required, unless inferred from the platform. | COMMAND [ARG...] |
| containerName | The name given to the started container. <br/> Required, unless inferred from the platform. | --name |
| env | Environment variables set in the container. This is a list of key-value pairs. | -e or --env |
| envFiles | This is a list of .env files. | --env-file |
| labels | Labels given to the started container. This is a list of key-value pairs. | --label |
| network | The name of the network to which the container will be connected. | --network |
| networkAlias | The network-scoped alias for the started container. | --network-alias |
| os | Default is Linux, the other option is Windows. The container operating system used. | N/A |
| ports | The ports to publish (map) from container to host. This is a list of objects (see below). | -p or --publish |
| portsPublishAll | Whether to publish all ports exposed by the Docker image.  Defaults to true if no ports are explicitly published. | -P |
| extraHosts | The hosts to add to the container for DNS resolution. This is a list of objects (see below). | --add-host |
| volumes | The volumes to map into the started container. This is a list of objects (see below). | -v or --volume |
| remove | Whether or not to remove the container after it stops. | --rm |
| customOptions | Any extra parameters to add before the image argument. No attempt is made to resolve conflicts with other options or validate this option. | (any) |

## ports object properties

| Property | Description | Default |
| --- | --- | --- |
| containerPort | The port number bound on the container. <br/> Required. |
| hostPort | The port number bound on the host. | (randomly selected by Docker) |
| protocol | The protocol for the binding (tcp or udp). | tcp |

## extraHosts object properties

| Property | Description |
| --- | --- |
| hostname | The hostname for DNS resolution. <br/> Required. |
| ip | The IP address associated with the above hostname. <br/> Required. |

## volumes object properties

| Property | Description | Default |
| --- | --- | --- |
| localPath | The path on the local machine that will be mapped. <br/> Required. |
| containerPath | The path in the container to which the local path will be mapped. <br/> Required. |
| permissions | Permissions the container has on the mapped path. Can be ro (read-only) or rw (read-write). | Container dependent.|
