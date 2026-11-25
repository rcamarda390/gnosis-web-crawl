---
title: "Resource Groups examples using AWS CLI: update-group"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_resource-groups_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Resource Groups examples using AWS CLI: update-group."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-resource-groups-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-resource-groups-code-examples-5.md
---

# Resource Groups examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_resource-groups_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Resource Groups examples using AWS CLI: update-group.

## update-group

<a name="resource-groups_UpdateGroup_cli_topic"></a>

The following code example shows how to use update-group.

AWS CLI
To update the description for a resource group
The following update-group example updates the description for the specified resource group.

```
aws resource-groups update-group \
    --group-name {{tbq-WebServer}} \
    --description {{"Resource group for all web server resources."}}
```
Output:

```
{
    "Group": {
        "GroupArn": "arn:aws:resource-groups:us-west-2:123456789012:group/tbq-WebServer",
        "Name": "tbq-WebServer",
        "Description": "Resource group for all web server resources."
    }
}
```
For more information, see [Update Groups](https://docs.aws.amazon.com/ARG/latest/userguide/updating-resource-groups.html) in the *AWS Resource Groups User Guide*.
+  For API details, see [UpdateGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/resource-groups/update-group.html) in *AWS CLI Command Reference*.
