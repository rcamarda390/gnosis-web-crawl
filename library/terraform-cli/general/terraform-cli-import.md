---
title: "Command: import"
category: general
audience: agent
tags: ["terraform-cli"]
source_url: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands/import
last_reviewed: 2026-12-10
verified_against: "Terraform CLI v1.9.x command reference snapshot 2026-12-10"
task: "Use Command: import."
relates_to:
  - by-subject/terraform-cli/general/terraform-cli-import-2.md
---

# Command: import

> Source: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands/import · Verified against: Terraform CLI v1.9.x command reference snapshot 2026-12-10 · Last reviewed: 2026-12-10 · Task: Use Command: import.

> Hands-on: Try the Import Terraform Configuration tutorial.

The terraform import command imports existing resources
into Terraform.

## Usage

Usage: terraform import [options] ADDRESS ID

Import will find the existing resource from ID and import it into your Terraform
state at the given ADDRESS.

ADDRESS must be a valid resource address.
Because any resource address is valid, the import command can import resources
into modules as well as directly into the root of your state.

ID is dependent on the resource type being imported. For example, for AWS EC2
instances it is the instance ID (i-abcd1234) but for AWS Route53 zones
it is the zone ID (Z12ABC4UGMOZ2N). Please reference the provider documentation for details
on the ID format. If you're unsure, feel free to just try an ID. If the ID
is invalid, you'll just receive an error message.

Warning: Terraform expects that each remote object it is managing will be
bound to only one resource address, which is normally guaranteed by Terraform
itself having created all objects. If you import existing objects into Terraform,
be careful to import each remote object to only one Terraform resource address.
If you import the same object multiple times, Terraform may exhibit unwanted
behavior. For more information on this assumption, see
the State section.

The command-line flags are all optional. The following flags are available:

## Usage (cont. 1)

* -config=path - Path to directory of Terraform configuration files that
  configure the provider for import. This defaults to your working directory.
  If this directory contains no Terraform configuration files, the provider
  must be configured via manual input or environmental variables.
* -input=true - Whether to ask for input for provider configuration.
* -lock=false - Don't hold a state lock during the operation. This is
  dangerous if others might concurrently run commands against the same
  workspace.
* -lock-timeout=0s - Duration to retry a state lock.
* -no-color - If specified, output won't contain any color.
* -parallelism=n - Limit the number of concurrent operation as Terraform
  walks the graph. Defaults
  to 10.
* -provider=provider - Deprecated Override the provider configuration to
  use when importing the object. By default, Terraform uses the provider specified
  in the configuration for the target resource, and that is the best behavior in most cases.
* -var 'foo=bar' - Set a variable in the Terraform configuration. This flag
  can be set multiple times. Variable values are interpreted as
  literal expressions in the
  Terraform language, so list and map values can be specified via this flag.
* -var-file=foo - Set variables in the Terraform configuration from
  a variable file. If
  a terraform.tfvars or any .auto.tfvars files are present in the current
  directory, they will be automatically loaded. terraform.tfvars is loaded
  first and the .auto.tfvars files after in alphabetical order. Any files
  specified by -var-file override any values set automatically from files in
  the working directory. This flag can be used multiple times. This is only
  useful with the -config flag.

For configurations using the HCP Terraform CLI integration or the remote backend
only, terraform import
also accepts the option
-ignore-remote-version.

## Usage (cont. 2)

For configurations using
the local backend only,
terraform import also accepts the legacy options
-state, -state-out, and -backup.
