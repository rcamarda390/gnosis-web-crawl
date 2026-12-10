---
title: "kubectl create configmap"
category: general
audience: agent
tags: ["kubectl"]
source_url: https://v1-35.docs.kubernetes.io/docs/reference/kubectl/generated/kubectl_create/kubectl_create_configmap
last_reviewed: 2026-12-10
verified_against: "kubectl v1.35 command reference snapshot 2026-12-10"
task: "Use kubectl create configmap."
relates_to:
  - by-subject/kubectl/general/kubectl-kubectl-create-kubectl-create-configmap-2.md
---

# kubectl create configmap

> Source: https://v1-35.docs.kubernetes.io/docs/reference/kubectl/generated/kubectl_create/kubectl_create_configmap · Verified against: kubectl v1.35 command reference snapshot 2026-12-10 · Last reviewed: 2026-12-10 · Task: Use kubectl create configmap.

Create a config map from a local file, directory or literal value

## Synopsis

Create a config map based on a file, directory, or specified literal value.

A single config map may package one or more key/value pairs.

When creating a config map based on a file, the key will default to the basename of the file, and the value will default to the file content. If the basename is an invalid key, you may specify an alternate key.

When creating a config map based on a directory, each file whose basename is a valid key in the directory will be packaged into the config map. Any directory entries except regular files are ignored (e.g. subdirectories, symlinks, devices, pipes, etc).

```
kubectl create configmap NAME [--from-file=[key=]source] [--from-literal=key1=value1] [--dry-run=server|client|none]
```

## Examples

```
  # Create a new config map named my-config based on folder bar
  kubectl create configmap my-config --from-file=path/to/bar

  # Create a new config map named my-config with specified keys instead of file basenames on disk
  kubectl create configmap my-config --from-file=key1=/path/to/bar/file1.txt --from-file=key2=/path/to/bar/file2.txt

  # Create a new config map named my-config with key1=config1 and key2=config2
  kubectl create configmap my-config --from-literal=key1=config1 --from-literal=key2=config2

  # Create a new config map named my-config from the key=value pairs in the file
  kubectl create configmap my-config --from-file=path/to/bar

  # Create a new config map named my-config from an env file
  kubectl create configmap my-config --from-env-file=path/to/foo.env --from-env-file=path/to/bar.env
```

## Options

| Flag | Description |
| --- | --- |
| --allow-missing-template-keys Default: true | If true, ignore any errors in templates when a field or map key is missing in the template. Only applies to golang and jsonpath output formats. |
| --append-hash | Append a hash of the configmap to its name. |
| --dry-run string[="unchanged"] Default: "none" | Must be "none", "server", or "client". If client strategy, only print the object that would be sent, without sending it. If server strategy, submit server-side request without persisting the resource. |
| --field-manager string Default: "kubectl-create" | Name of the manager used to track field ownership. |
| --from-env-file strings | Specify the path to a file to read lines of key=val pairs to create a configmap. |
| --from-file strings | Key file can be specified using its file path, in which case file basename will be used as configmap key, or optionally with a key and file path, in which case the given key will be used. Specifying a directory will iterate each named file in the directory whose basename is a valid configmap key. |
| --from-literal strings | Specify a key and literal value to insert in configmap (i.e. mykey=somevalue) |
| -h, --help | help for configmap |
| -o, --output string | Output format. One of: (json, yaml, kyaml, name, go-template, go-template-file, template, templatefile, jsonpath, jsonpath-as-json, jsonpath-file). |
| --save-config | If true, the configuration of current object will be saved in its annotation. Otherwise, the annotation will be unchanged. This flag is useful when you want to perform kubectl apply on this object in the future. |
| --show-managed-fields | If true, keep the managedFields when printing objects in JSON or YAML format. |
| --template string | Template string or path to template file to use when -o=go-template, -o=go-template-file. The template format is golang templates [http://golang.org/pkg/text/template/#pkg-overview]. |
