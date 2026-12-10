---
title: "Command: state mv: Example: Move a Resource Into a Module"
category: general
audience: agent
tags: ["terraform-cli"]
source_url: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands/state/mv
last_reviewed: 2026-12-10
verified_against: "Terraform CLI v1.9.x command reference snapshot 2026-12-10"
task: "Use Command: state mv: Example: Move a Resource Into a Module."
relates_to:
  - by-subject/terraform-cli/general/terraform-cli-state-mv.md
---

# Command: state mv

> Source: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands/state/mv · Verified against: Terraform CLI v1.9.x command reference snapshot 2026-12-10 · Last reviewed: 2026-12-10 · Task: Use Command: state mv: Example: Move a Resource Into a Module.

## Example: Move a Resource Into a Module

If you originally wrote a resource in your root module but now wish to refactor
it into a child module, you can move the resource block into the child
module configuration, removing the original in the root module, and then
run the following command to tell Terraform to treat it as a move:

```
terraform state mv packet_device.worker module.worker.packet_device.worker
```

In the above example the new resource has the same name but a different module
address. You could also change the resource name at the same time, if the new
module organization suggests a different naming scheme:

```
terraform state mv packet_device.worker module.worker.packet_device.main
```

## Example: Move a Module Into a Module

You can also refactor an entire module into a child module. In the
configuration, move the module block representing the module into a different
module and then pair that change with a command like the following:

```
terraform state mv module.app module.parent.module.app
```

## Example: Move a Particular Instance of a Resource using count

A resource defined with the count meta-argument
has multiple instances that are each identified by an integer. You can
select a particular instance by including an explicit index in your given
address:

```
$ terraform state mv 'packet_device.worker[0]' 'packet_device.helper[0]'
```

A resource that doesn't use count or for_each has only a single resource
instance whose address is the same as the resource itself, and so you can
move from an address not containing an index to an address containing an index,
or the opposite, as long as the address type you use matches whether and how
each resource is configured:

```
$ terraform state mv 'packet_device.main' 'packet_device.all[0]'
```

Brackets ([, ]) have a special meaning in some shells, so you may need to
quote or escape the address in order to pass it literally to Terraform.
The above examples show the typical quoting syntax for Unix-style shells.

## Example: Move a Resource configured with for\_each

A resource defined with the for_each meta-argument
has multiple instances that are each identified by an string. You can
select a particular instance by including an explicit key in your given
address.

However, the syntax for strings includes quotes and the quote symbol often
has special meaning in command shells, so you'll need to use the appropriate
quoting and/or escaping syntax for the shell you are using. For example:

Unix-style shells, such as on Linux or macOS:

```
terraform state mv 'packet_device.worker["example123"]' 'packet_device.helper["example456"]'
```

Windows Command Prompt (cmd.exe):

```
terraform state mv packet_device.worker[\"example123\"] packet_device.helper[\"example456\"]
```

PowerShell:

```
terraform state mv 'packet_device.worker[\"example123\"]' 'packet_device.helper[\"example456\"]'
```

Aside from the use of strings instead of integers for instance keys, the
treatment of for_each resources is similar to count resources and so
the same combinations of addresses with and without index components is
valid as described in the previous section.
