---
title: "GuardDuty examples using AWS CLI: update-ip-set"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_guardduty_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use GuardDuty examples using AWS CLI: update-ip-set."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-guardduty-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-guardduty-code-examples-9.md
---

# GuardDuty examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_guardduty_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GuardDuty examples using AWS CLI: update-ip-set.

## update-ip-set

<a name="guardduty_UpdateIpSet_cli_topic"></a>

The following code example shows how to use update-ip-set.

AWS CLI
To update a trusted IP set
The following update-ip-set example shows how to update the details of a trusted IP set.

```
aws guardduty update-ip-set \
    --detector-id {{12abc34d567e8fa901bc2d34eexample}} \
    --ip-set-id {{d4b94fc952d6912b8f3060768example}} \
    --location {{https://amzn-s3-demo-bucket.s3-us-west-2.amazonaws.com/customtrustlist2.csv}}
```
This command produces no output.
For more information, see [Working with Trusted IP Lists and Threat Lists](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_upload_lists.html) in the *GuardDuty User Guide*.
+  For API details, see [UpdateIpSet](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/guardduty/update-ip-set.html) in *AWS CLI Command Reference*.
