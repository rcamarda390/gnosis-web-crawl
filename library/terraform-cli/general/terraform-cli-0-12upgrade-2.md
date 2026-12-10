---
title: "Command: 0.12upgrade: Batch Usage"
category: general
audience: agent
tags: ["terraform-cli"]
source_url: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands/0.12upgrade
last_reviewed: 2026-12-10
verified_against: "Terraform CLI v1.9.x command reference snapshot 2026-12-10"
task: "Use Command: 0.12upgrade: Batch Usage."
relates_to:
  - by-subject/terraform-cli/general/terraform-cli-0-12upgrade.md
---

# Command: 0.12upgrade

> Source: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands/0.12upgrade · Verified against: Terraform CLI v1.9.x command reference snapshot 2026-12-10 · Last reviewed: 2026-12-10 · Task: Use Command: 0.12upgrade: Batch Usage.

## Batch Usage

After you've experimented with the 0.12upgrade command in some confined
situations, if you have a repository containing multiple modules you may
wish to batch-upgrade them all and review them together. Recursive upgrades
are not supported by the tool itself, but if you are on a Unix-style system
you can achieve this using the find command as follows:

```
find . -name '*.tf' -printf "%h\n" | uniq | xargs -n1 terraform 0.12upgrade -yes
```

On Mac OS X, the find included with the system does not support the -printf argument. You can install GNU find using Homebrew in order to use that argument:

```
brew install findutils
```

Once installed, run the above command line using gfind instead of find.

Note that the above includes the -yes option to override the interactive
prompt, so be sure you have a clean work tree before running it.

Because upgrading requires access to the configuration's provider plugins,
all of the directories must be initialized with terraform init prior to
running the above.
