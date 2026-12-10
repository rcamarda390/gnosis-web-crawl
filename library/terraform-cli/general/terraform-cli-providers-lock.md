---
title: "Command: terraform providers lock"
category: general
audience: agent
tags: ["terraform-cli"]
source_url: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands/providers/lock
last_reviewed: 2026-12-10
verified_against: "Terraform CLI v1.9.x command reference snapshot 2026-12-10"
task: "Use Command: terraform providers lock."
relates_to:
  - by-subject/terraform-cli/general/terraform-cli-providers-lock-2.md
---

# Command: terraform providers lock

> Source: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands/providers/lock · Verified against: Terraform CLI v1.9.x command reference snapshot 2026-12-10 · Last reviewed: 2026-12-10 · Task: Use Command: terraform providers lock.

The terraform providers lock consults upstream registries (by default) in
order to write provider dependency information into
the dependency lock file.

The common way to update the dependency lock file is as a side-effect of normal
provider installation during
terraform init, but there are several situations where that
automatic approach may not be sufficient:

* If you are running Terraform in an environment that uses
  alternative provider installation methods,
  such as filesystem or network mirrors, normal provider installation will not
  access the origin registry for a provider and therefore Terraform will not
  be able to populate all of the possible package checksums for the selected
  provider versions.

  If you use terraform providers lock to write the official release checksums for a
  provider into the dependency lock file then future terraform init runs
  will verify the packages available in your selected mirror against the
  official checksums previously recorded, giving additional certainty that
  the mirror is serving the provider packages it is claiming to.
* If your team runs Terraform across a number of different platforms (e.g.
  on both Windows and Linux) and the upstream registry for a provider is unable
  to provide signed checksums using the latest hashing scheme, subsequent runs
  of Terraform on other platforms may
  add additional checksums to the lock file.
  You can avoid that by pre-populating hashes for all of the platforms you
  intend to use, using the terraform providers lock command.

terraform providers lock is available only in Terraform v0.14 or later.

## Usage

Usage: terraform providers lock [options] [providers...]

With no additional command line arguments, terraform providers lock will
analyze the configuration in the current working directory to find all of
the providers it depends on, and it will fetch the necessary data about those
providers from their origin registries and then update
the dependency lock file to
include a selected version for each provider and all of the package checksums
that are covered by the provider developer's cryptographic signature.

Warning: The terraform providers lock command prints information
about what it has fetched and whether each package was signed using a
cryptographic signature, but it cannot automatically verify that the
providers are trustworthy and that they comply with your local system
policies or relevant regulations. Review the signing key information
in the output to confirm that you trust all of the signers before committing
the updated lock file to your version control system.

If you list one or more provider source addresses on the command line then
terraform providers lock will restrict its work only to those providers,
leaving the lock entries for other providers (if any) unchanged.

You can customize the default behavior using the following additional option:
