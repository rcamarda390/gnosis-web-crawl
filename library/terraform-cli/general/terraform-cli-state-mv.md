---
title: "Command: state mv"
category: general
audience: agent
tags: ["terraform-cli"]
source_url: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands/state/mv
last_reviewed: 2026-12-10
verified_against: "Terraform CLI v1.9.x command reference snapshot 2026-12-10"
task: "Use Command: state mv."
relates_to:
  - by-subject/terraform-cli/general/terraform-cli-state-mv-2.md
---

# Command: state mv

> Source: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands/state/mv · Verified against: Terraform CLI v1.9.x command reference snapshot 2026-12-10 · Last reviewed: 2026-12-10 · Task: Use Command: state mv.

The main function of Terraform state is
to track the bindings between resource instance addresses in your configuration
and the remote objects they represent. Normally Terraform automatically
updates the state in response to actions taken when applying a plan, such as
removing a binding for an remote object that has now been deleted.

You can use terraform state mv in the less common situation where you wish
to retain an existing remote object but track it as a different resource
instance address in Terraform, such as if you have renamed a resource block
or you have moved it into a different module in your configuration.

## Usage

Usage: terraform state mv [options] SOURCE DESTINATION

Terraform will look in the current state for a resource instance, resource,
or module that matches the given address, and if successful it will move the
remote objects currently associated with the source to be tracked instead
by the destination.

Both the source and destination addresses must use
resource address syntax, and
they must both refer to the same kind of object: you can only move a resource
instance to another resource instance, a whole module instance to another
whole module instance, etc. Furthermore, if you are moving a resource or
a resource instance then you can only move it to a new address with the
same resource type.

The most common uses for terraform state mv are when you have renamed a
resource block in your configuration or you've moved a resource block into
a child module, in both cases with the intention of retaining the existing
object but tracking it under a new name. By default Terraform will understand
moving or renaming a resource configuration as a request to delete the old
object and create a new object at the new address, and so terraform state mv
allows you to override that interpretation by pre-emptively attaching the
existing object to the new address in Terraform.

*Warning:* If you are using Terraform in a collaborative environment, you
must ensure that when you are using terraform state mv for a code refactoring
purpose you communicate carefully with your coworkers to ensure that nobody
makes any other changes between your configuration change and your
terraform state mv command, because otherwise they might inadvertently create
a plan that will destroy the old object and create a new object at the new
address.

This command also accepts the following options:

## Usage (cont. 1)

* -dry-run - Report all of the resource instances that match the given
  address without actually "forgetting" any of them.
* -lock=false - Don't hold a state lock during the operation. This is
  dangerous if others might concurrently run commands against the same
  workspace.
* -lock-timeout=DURATION - Unless locking is disabled with -lock=false,
  instructs Terraform to retry acquiring a lock for a period of time before
  returning an error. The duration syntax is a number followed by a time
  unit letter, such as "3s" for three seconds.

For configurations using the HCP Terraform CLI integration or the remote backend
only, terraform state mv
also accepts the option
-ignore-remote-version.

The legacy options -backup and -backup-out
operate on a local state file only. Configurations using
the remote backend
must specify a local state file with the -state
option in order to use the -backup and -backup-out
options.

For configurations using
the local state mv only,
terraform state mv also accepts the legacy options
-state, -state-out, -backup, and -backup-out.

## Example: Rename a Resource

Renaming a resource means making a configuration change like the following:

```
-resource "packet_device" "worker" {
+resource "packet_device" "helper" {
   # ...
 }
```

To tell Terraform that it should treat the new "helper" resource as a rename
of the old "worker" resource, you can pair the above configuration change
with the following command:

```
terraform state mv packet_device.worker packet_device.helper
```
