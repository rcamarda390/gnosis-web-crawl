---
title: "Command: init: Child Module Installation"
category: general
audience: agent
tags: ["terraform-cli"]
source_url: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands/init
last_reviewed: 2026-12-10
verified_against: "Terraform CLI v1.9.x command reference snapshot 2026-12-10"
task: "Use Command: init: Child Module Installation."
relates_to:
  - by-subject/terraform-cli/general/terraform-cli-init.md
  - by-subject/terraform-cli/general/terraform-cli-init-3.md
---

# Command: init

> Source: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands/init · Verified against: Terraform CLI v1.9.x command reference snapshot 2026-12-10 · Last reviewed: 2026-12-10 · Task: Use Command: init: Child Module Installation.

## Child Module Installation

During init, the configuration is searched for module blocks, and the source
code for referenced modules is retrieved from the locations
given in their source arguments.

Re-running init with modules already installed will install the sources for
any modules that were added to configuration since the last init, but will not
change any already-installed modules. Use -upgrade to override this behavior,
updating all modules to the latest available source code.

To skip child module installation, use -get=false. Note that some other init
steps can complete only when the module tree is complete, so it's recommended
to use this flag only when the working directory was already previously
initialized with its child modules.

## Plugin Installation

Most Terraform providers are published separately from Terraform as plugins.
During init, Terraform searches the configuration for both direct and indirect
references to providers and attempts to install the plugins for those providers.

For providers that are published in either
the public Terraform Registry or in a
third-party provider registry, terraform init will automatically find,
download, and install the necessary provider plugins. If you cannot or do not
wish to install providers from their origin registries, you can customize how
Terraform installs providers using
the provider installation settings in the CLI configuration.

For more information about specifying which providers are required for each
of your modules, see Provider Requirements.

After successful installation, Terraform writes information about the selected
providers to the dependency lock file.
You should commit this file to your version control system to ensure that
when you run terraform init again in future Terraform will select exactly
the same provider versions. Use the -upgrade option if you want Terraform
to ignore the dependency lock file and consider installing newer versions.

You can modify terraform init's plugin behavior with the following options:

* -upgrade Upgrade all previously-selected plugins to the newest version
  that complies with the configuration's version constraints. This will
  cause Terraform to ignore any selections recorded in the dependency lock
  file, and to take the newest available version matching the configured
  version constraints.
* -get-plugins=false — Skip plugin installation.

## Plugin Installation (cont. 1)

  Note: Since Terraform 0.13, this option has been superseded by the
  provider_installation and
  plugin_cache_dir settings.
  It should not be used in Terraform versions 0.13+, and this option
  was removed in Terraform 0.15.
* -plugin-dir=PATH — Force plugin installation to read plugins *only* from
  the specified directory, as if it had been configured as a filesystem_mirror
  in the CLI configuration. If you intend to routinely use a particular
  filesystem mirror then we recommend
  configuring Terraform's installation methods globally.
  You can use -plugin-dir as a one-time override for exceptional situations,
  such as if you are testing a local build of a provider plugin you are
  currently developing.
* -lockfile=MODE Set a dependency lockfile mode.

The valid values for the lockfile mode are as follows:

* readonly: suppress the lockfile changes, but verify checksums against the
  information already recorded. It conflicts with the -upgrade flag. If you
  update the lockfile with third-party dependency management tools, it would be
  useful to control when it changes explicitly.

## Running terraform init in automation

For teams that use Terraform as a key part of a change management and
deployment pipeline, it can be desirable to orchestrate Terraform runs in some
sort of automation in order to ensure consistency between runs, and provide
other interesting features such as integration with version control hooks.

There are some special concerns when running init in such an environment,
including optionally making plugins available locally to avoid repeated
re-installation. For more information, see
the Running Terraform in Automation tutorial.
