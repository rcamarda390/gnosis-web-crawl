---
title: "Lightsail examples using AWS CLI: get-export-snapshot-records (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_lightsail_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Lightsail examples using AWS CLI: get-export-snapshot-records (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lightsail-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lightsail-code-examples-30.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lightsail-code-examples-32.md
---

# Lightsail examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_lightsail_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Lightsail examples using AWS CLI: get-export-snapshot-records (cont. 2).

## get-export-snapshot-records (cont. 2)

For more information, see [Track snapshot export status in Lightsail](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-task-monitor.html) in the *Amazon Lightsail User Guide*.
+  For API details, see [GetExportSnapshotRecords](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lightsail/get-export-snapshot-records.html) in *AWS CLI Command Reference*.

## get-instance-access-details

<a name="lightsail_GetInstanceAccessDetails_cli_topic"></a>

The following code example shows how to use get-instance-access-details.

AWS CLI
To get host key information for an instance
The following get-instance-access-details example displays host key information for instance WordPress_Multisite-1.

```
aws lightsail get-instance-access-details \
    --instance-name {{WordPress_Multisite-1}}
```
Output:
