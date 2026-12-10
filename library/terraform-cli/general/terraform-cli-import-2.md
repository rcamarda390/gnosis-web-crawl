---
title: "Command: import: Provider Configuration"
category: general
audience: agent
tags: ["terraform-cli"]
source_url: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands/import
last_reviewed: 2026-12-10
verified_against: "Terraform CLI v1.9.x command reference snapshot 2026-12-10"
task: "Use Command: import: Provider Configuration."
relates_to:
  - by-subject/terraform-cli/general/terraform-cli-import.md
---

# Command: import

> Source: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands/import · Verified against: Terraform CLI v1.9.x command reference snapshot 2026-12-10 · Last reviewed: 2026-12-10 · Task: Use Command: import: Provider Configuration.

## Provider Configuration

Terraform will attempt to load configuration files that configure the
provider being used for import. If no configuration files are present or
no configuration for that specific provider is present, Terraform will
prompt you for access credentials. You may also specify environmental variables
to configure the provider.

The only limitation Terraform has when reading the configuration files
is that the import provider configurations must not depend on non-variable
inputs. For example, a provider configuration cannot depend on a data
source.

As a working example, if you're importing AWS resources and you have a
configuration file with the contents below, then Terraform will configure
the AWS provider with this file.

```
variable "access_key" {}
variable "secret_key" {}

provider "aws" {
  access_key = "${var.access_key}"
  secret_key = "${var.secret_key}"
}
```

## Example: Import into Resource

This example will import an AWS instance into the aws_instance resource named foo:

```
$ terraform import aws_instance.foo i-abcd1234
```

## Example: Import into Module

The example below will import an AWS instance into the aws_instance resource named bar into a module named foo:

```
$ terraform import module.foo.aws_instance.bar i-abcd1234
```

## Example: Import into Resource configured with count

The example below will import an AWS instance into the first instance of the aws_instance resource named baz configured with
count:

```
$ terraform import 'aws_instance.baz[0]' i-abcd1234
```

## Example: Import into Resource configured with for\_each

The example below will import an AWS instance into the "example" instance of the aws_instance resource named baz configured with
for_each:

Linux, Mac OS, and UNIX:

```
$ terraform import 'aws_instance.baz["example"]' i-abcd1234
```

PowerShell:

```
$ terraform import 'aws_instance.baz[\"example\"]' i-abcd1234
```

Windows cmd.exe:

```
$ terraform import aws_instance.baz[\"example\"] i-abcd1234
```
