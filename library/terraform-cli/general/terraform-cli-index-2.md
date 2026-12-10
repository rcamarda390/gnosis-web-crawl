---
title: "Basic CLI Features: Switching working directory with -chdir"
category: general
audience: agent
tags: ["terraform-cli"]
source_url: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands
last_reviewed: 2026-12-10
verified_against: "Terraform CLI v1.9.x command reference snapshot 2026-12-10"
task: "Use Basic CLI Features: Switching working directory with -chdir."
relates_to:
  - by-subject/terraform-cli/general/terraform-cli-index.md
---

# Basic CLI Features

> Source: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands · Verified against: Terraform CLI v1.9.x command reference snapshot 2026-12-10 · Last reviewed: 2026-12-10 · Task: Use Basic CLI Features: Switching working directory with -chdir.

## Switching working directory with -chdir

The usual way to run Terraform is to first switch to the directory containing
the .tf files for your root module (for example, using the cd command), so
that Terraform will find those files automatically without any extra arguments.

In some cases though — particularly when wrapping Terraform in automation
scripts — it can be convenient to run Terraform from a different directory than
the root module directory. To allow that, Terraform supports a global option
-chdir=... which you can include before the name of the subcommand you intend
to run:

```
terraform -chdir=environments/production apply
```

The chdir option instructs Terraform to change its working directory to the
given directory before running the given subcommand. This means that any files
that Terraform would normally read or write in the current working directory
will be read or written in the given directory instead.

There are two exceptions where Terraform will use the original working directory
even when you specify -chdir=...:

* Settings in the CLI Configuration are not for a specific
  subcommand and Terraform processes them before acting on the -chdir
  option.
* In case you need to use files from the original working directory as part
  of your configuration, a reference to path.cwd in the configuration will
  produce the original working directory instead of the overridden working
  directory. Use path.root to get the root module directory.

## Shell Tab-completion

If you use either bash or zsh as your command shell, Terraform can provide
tab-completion support for all command names and some command arguments.

To add the necessary commands to your shell profile, run the following command:

```
terraform -install-autocomplete
```

After installation, it is necessary to restart your shell or to re-read its
profile script before completion will be activated.

To uninstall the completion hook, assuming that it has not been modified
manually in the shell profile, run the following command:

```
terraform -uninstall-autocomplete
```

## Upgrade and Security Bulletin Checks

The Terraform CLI commands interact with the HashiCorp service
Checkpoint to check for the availability
of new versions and for critical security bulletins about the current version.

One place where the effect of this can be seen is in terraform version, where
it is used by default to indicate in the output when a newer version is
available.

Only anonymous information, which cannot be used to identify the user or host,
is sent to Checkpoint. An anonymous ID is sent which helps de-duplicate warning
messages. Both the anonymous id and the use of checkpoint itself are completely
optional and can be disabled.

Checkpoint itself can be entirely disabled for all HashiCorp products by
setting the environment variable CHECKPOINT_DISABLE to any non-empty value.

Alternatively, settings in
the CLI configuration file can be used to
disable checkpoint features. The following checkpoint-related settings are
supported in this file:

* disable_checkpoint - set to true to disable checkpoint calls
  entirely. This is similar to the CHECKPOINT_DISABLE environment variable
  described above.
* disable_checkpoint_signature - set to true to disable the use of an
  anonymous signature in checkpoint requests. This allows Terraform to check
  for security bulletins but does not send the anonymous signature in these
  requests.

The Checkpoint client code used
by Terraform is available for review by any interested party.
