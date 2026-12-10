---
title: "Command: terraform providers lock: Lock Entries for In-house Providers"
category: general
audience: agent
tags: ["terraform-cli"]
source_url: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands/providers/lock
last_reviewed: 2026-12-10
verified_against: "Terraform CLI v1.9.x command reference snapshot 2026-12-10"
task: "Use Command: terraform providers lock: Lock Entries for In-house Providers."
relates_to:
  - by-subject/terraform-cli/general/terraform-cli-providers-lock.md
  - by-subject/terraform-cli/general/terraform-cli-providers-lock-2.md
---

# Command: terraform providers lock

> Source: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands/providers/lock · Verified against: Terraform CLI v1.9.x command reference snapshot 2026-12-10 · Last reviewed: 2026-12-10 · Task: Use Command: terraform providers lock: Lock Entries for In-house Providers.

## Lock Entries for In-house Providers

An *in-house provider* is one that isn't published on a real Terraform provider
registry because it's developed and used only within a particular organization and
distributed via either a filesystem mirror or network mirror.

By default, terraform providers lock assumes all providers are available
at a Terraform provider registry and tries to contact the origin registries
in order to get access to the most detailed information about the provider
packages.

To create a lock entry for a particular provider that is available only in a
local mirror, you can use either the -fs-mirror or -net-mirror command
line options to override the default behavior of consulting the provider's
origin registry:

```
terraform providers lock \
  -fs-mirror=/usr/local/terraform/providers
  -platform=windows_amd64 \
  -platform=darwin_amd64 \
  -platform=linux_amd64 \
  tf.example.com/ourcompany/ourplatform
```

(The above example uses Unix-style shell wrapping syntax for readability. If
you are running the command on Windows then you will need to put all of the
arguments on a single line, and remove the backslashes.)

Because the command above includes the provider source address
tf.example.com/ourcompany/ourplatform, terraform providers lock will only
attempt to access that particular provider and will leave the lock entries
for any other providers unchanged. If you have a variety of different providers
available from different sources, you can run terraform providers lock
multiple times and specify a different subset of your providers each time.

The -fs-mirror and -net-mirror options have the same meaning as
filesystem_mirror and network_mirror blocks in
the provider installation methods configuration,
but specify only a single method in order to be explicit about where you
intend to derive the package checksum information from.

## Lock Entries for In-house Providers (cont. 1)

Note that only an origin registry can provide official checksums covered by
the original developer's cryptographic signature. Lock entries created from
filesystem or network mirrors will therefore cover only the exact platforms
you requested, and the recorded checksums will be those reported by the
mirror, rather than the origin registry's official checksums. If you want
to ensure that the recorded checksums are the ones signed by the original
provider publisher, run this command *without* either the -fs-mirror or
-net-mirror options to fetch all information from origin registries.

If you wish, you can publish your in-house providers via an in-house provider
registry, which will then allow locking and installation of those providers
without any special options or additional CLI configuration. For more
information, see
the provider registry protocol.
