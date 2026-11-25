---
title: "Using upgrade debug mode to upgrade AWS CLI version 1 to AWS CLI version 2: How it works (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-upgrade-debug-mode.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Using upgrade debug mode to upgrade AWS CLI version 1 to AWS CLI version 2: How it works (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-upgrade-debug-mode.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-upgrade-debug-mode-3.md
---

# Using upgrade debug mode to upgrade AWS CLI version 1 to AWS CLI version 2

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-upgrade-debug-mode.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Using upgrade debug mode to upgrade AWS CLI version 1 to AWS CLI version 2: How it works (cont. 2).

## How it works (cont. 2)

| Breaking change | On v1, migrate to v2 behavior | On v2, retain v1 behavior |
| --- | --- | --- |
| [Environment variable added to set text file encoding](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) | Unset the PYTHONUTF8 and PYTHONIOENCODING environment variables. | Set the AWS\_CLI\_FILE\_ENCODING environment variable to the encoding specified in v1. |
| [Binary parameters are passed as base64-encoded strings by default](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) | Encode the value of the parameter with base64. If the parameter is being loaded from a file, encode the file contents with base64. | Set the cli\_binary\_format setting to raw-in-base64-out. |
| [Improved Amazon S3 handling of file properties and tags for multipart copies](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) | N/A. Cannot migrate to version 2 behavior in version 1. | Use the --copy-props none parameter. |
| [No automatic retrieval of http:// or https:// URLs for parameters](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) | Use curl (or alternative tools) to download the contents of the URLs to a local file. Then, load the file contents to the parameter with [file://](https://docs.aws.amazon.com/cli/v1/userguide/cli-usage-parameters-file.html). Alternatively, configure cli\_follow\_urlparam to false to specify the raw URL as the paramater value. | N/A. Impossible to retain version 1 behavior in version 2. |
| [Pager used for all output by default](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) | N/A. Cannot migrate to version 2 behavior in version 1. | Set the cli\_pager setting or AWS\_PAGER variable to an empty string. |
| [Timestamp output values are standardized to ISO 8601 format](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) | Set the cli\_timestamp\_format setting to iso8601. | Set the cli\_timestamp\_format setting to wire. |

## How it works (cont. 3)

| Breaking change | On v1, migrate to v2 behavior | On v2, retain v1 behavior |
| --- | --- | --- |
| [Improved handling of CloudFormation deployments that result in no changes](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) | Use the --no-fail-on-empty-changeset parameter. | Use the --fail-on-empty-changeset parameter. |
| [Changed default behavior for Regional Amazon S3 endpoint for us-east-1 Region](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) | Set the AWS\_ENDPOINT\_URL\_S3 environment variable or the --endpoint-url command line option to the us-east-1 [regional URL](https://docs.aws.amazon.com/general/latest/gr/s3.html#s3_region). | Use the --region aws-global command line option. |
| [ecr get-login removed and replaced with ecr get-login-password](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) | (1.17.10 or later) Use [ecr get-login removed and replaced with ecr get-login-password](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) and pipe the output into a docker command. | N/A. Impossible to retain version 1 behavior in version 2. |
| [AWS CLI version 2 support for plugins is changing](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) | N/A. Cannot migrate to version 2 behavior in version 1. | Configure the [cli\_legacy\_plugin\_path](https://docs.aws.amazon.com/cli/latest/topic/config-vars.html#plugins) to the [plugins] section of the configuration file. Test plugins in version 2, lock your version 2 version, and test your plugins each time you upgrade. |
| [Hidden alias support removed](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) | Switch from using the obsolete hidden alias to [Hidden alias support removed](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) that works in all versions. | N/A. Impossible to retain version 1 behavior in version 2. |
