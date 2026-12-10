---
title: "Command: terraform providers lock: Usage (cont. 1)"
category: general
audience: agent
tags: ["terraform-cli"]
source_url: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands/providers/lock
last_reviewed: 2026-12-10
verified_against: "Terraform CLI v1.9.x command reference snapshot 2026-12-10"
task: "Use Command: terraform providers lock: Usage (cont. 1)."
relates_to:
  - by-subject/terraform-cli/general/terraform-cli-providers-lock.md
  - by-subject/terraform-cli/general/terraform-cli-providers-lock-3.md
---

# Command: terraform providers lock

> Source: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands/providers/lock · Verified against: Terraform CLI v1.9.x command reference snapshot 2026-12-10 · Last reviewed: 2026-12-10 · Task: Use Command: terraform providers lock: Usage (cont. 1).

## Usage (cont. 1)

* -fs-mirror=PATH - Direct Terraform to look for provider packages in the
  given local filesystem mirror directory, instead of in upstream registries.
  The given directory must use the usual filesystem mirror directory layout.
* -net-mirror=URL - Direct Terraform to look for provider packages in the
  given network mirror service, instead of in upstream registries. The
  given URL must implement
  the Terraform provider network mirror protocol.
* -platform=OS_ARCH - Specify a platform you intend to use to work with this
  Terraform configuration. Terraform will ensure that the providers are all
  available for the given platform and will save enough package checksums in
  the lock file to support *at least* the specified platforms.

  Use this option multiple times to include checksums for multiple target
  systems.

  Target platform names consist of an operating system and a CPU
  architecture. For example, linux_amd64 selects the Linux operating system
  running on an AMD64 or x86\_64 CPU.

  There is more detail on this option in the following section.
* -enable-plugin-cache - Enable the usage of the globally configured plugin cache.
  This will speed up the locking process. This is not enabled by default since
  the plugin cache is not an authoritative source. As the
  terraform provider lock command is used to ensure no untrusted provider
  versions can be used installing the plugins from the cache is considered risky.

## Specifying Target Platforms

In your environment you may, for example, have both developers who work with
your Terraform configuration on their Windows or macOS workstations *and*
automated systems that apply the configuration while running on Linux.

In that situation, you could choose to verify that all of your providers support
all of those platforms, and to pre-populate the lock file with the necessary
checksums, by running terraform providers lock and specifying those three
platforms:

```
terraform providers lock \
  -platform=windows_amd64 \ # 64-bit Windows
  -platform=darwin_amd64 \  # 64-bit macOS
  -platform=linux_amd64     # 64-bit Linux
```

(The above example uses Unix-style shell wrapping syntax for readability. If
you are running the command on Windows then you will need to put all of the
arguments on a single line, and remove the backslashes and comments.)
