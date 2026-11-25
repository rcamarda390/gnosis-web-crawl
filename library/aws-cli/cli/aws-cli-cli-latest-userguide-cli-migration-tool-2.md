---
title: "Using AWS CLI v1-to-v2 Migration Tool to upgrade AWS CLI version 1 to AWS CLI version 2: Dry-run Mode (default)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-migration-tool.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Using AWS CLI v1-to-v2 Migration Tool to upgrade AWS CLI version 1 to AWS CLI version 2: Dry-run Mode (default)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-migration-tool.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-migration-tool-3.md
---

# Using AWS CLI v1-to-v2 Migration Tool to upgrade AWS CLI version 1 to AWS CLI version 2

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-migration-tool.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Using AWS CLI v1-to-v2 Migration Tool to upgrade AWS CLI version 1 to AWS CLI version 2: Dry-run Mode (default).

## Dry-run Mode (default)

<a name="migration-tool-usage-dryrun"></a>

With dry-run mode, you can automatically detect AWS CLI version 1 commands that are subject to breaking changes without modifying the input script:

```bash
$ migrate-aws-cli --script upload_s3_files.sh
```

## Auto-fix Mode

<a name="migration-tool-usage-autofix"></a>

With auto-fix mode, you can automatically detect and update AWS CLI version 1 commands in the input script to mitigate breakage from changes introduced in AWS CLI version 2, where possible:

```bash
$ migrate-aws-cli --script upload_s3_files.sh --fix
```

Optionally, you can supply an output path via the --output parameter to write the updated script, rather than updating the input script:

```bash
$ migrate-aws-cli --script upload_s3_files.sh --output upload_s3_files_v2.sh --fix
```

## Interactive Mode

<a name="migration-tool-usage-interactive"></a>

With interactive mode, you can automatically detect AWS CLI version 1 commands that are subject to breaking changes. Most findings will show a suggested fix to mitigate breakage in AWS CLI version 2. You can review the suggested fixes and decide whether to apply them. Optionally, supply an output path via the --output parameter to control where to write the updated script:

```bash
$ migrate-aws-cli --script upload_s3_files.sh --interactive \
--output upload_s3_files_v2.sh
```

The following output snippet is an example finding in interactive mode:

```
14 14│
15 15│ aws s3 ls s3://mybucket
16 16│
17   │-aws s3 cp s3://amzn-demo-bucket s3://amzn-demo-bucket2 --recursive
   17│+aws s3 cp s3://amzn-demo-bucket s3://amzn-demo-bucket2 --recursive --copy-props none
18 18│
19 19│ TEMPLATE_KEY="cloudformation/$(basename "$TEMPLATE_FILE")"
20 20│

examples/upload_s3_files.sh:17 [s3-copy] In AWS CLI v2, object properties will be copied
from the source in multipart copies between S3 buckets. If a copy is or becomes multipart
after upgrading to AWS CLI v2, extra API calls will be made. See
https://docs.aws.amazon.com/cli/latest/userguide/cliv2-migration-changes.html#cliv2-migration-s3-copy-metadata.

Apply this fix? [y] yes, [n] no, [a] accept all of type, [r] reject all of type, [u] update all,
[s] save and exit, [q] quit:
```

The suggested fix is shown in a format similar to a Git diff. The migration tool suggests the removal of lines starting with a -, and suggests adding lines starting with a +. In the previous example, the suggestion can be interpreted as adding the --copy-props none parameter to the AWS CLI version 1 command that executes an Amazon S3 copy.

## Interactive Mode (cont. 1)

For each suggested fix, you can enter any of the following controls:
+ Enter y to accept the suggested fix.
+ Enter n to reject the current fix.
+ Enter a to accept all fixes with the same type.
+ Enter r to reject all fixes with the same type.
+ Enter u to accept all remaining fixes.
+ Enter s to save and exit.
+ Enter q to quit without saving.

Some findings may be flagged for manual review without a suggested fix. You should review these findings and verify whether you are impacted by the referenced breaking changes. If you are impacted by these findings, you should follow the guidance specified in the finding description to make the necessary changes to avoid or prepare for the breaking changes introduced in AWS CLI version 2.

## Limitations

<a name="migration-tool-limitations"></a>

The AWS CLI v1-to-v2 Migration Tool does not currently support every breaking change introduced with AWS CLI version 2, and has false positive cases where it outputs detections for commands even if no breaking changes would actually be faced.

We strongly recommend customers understand [Breaking changes between AWS CLI version 1 and AWS CLI version 2](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) published in [New features and changes in the AWS CLI version 2](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md).
