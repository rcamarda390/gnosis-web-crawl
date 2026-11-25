---
title: "Resource Explorer examples using AWS CLI: update-view"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_resource-explorer-2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Resource Explorer examples using AWS CLI: update-view."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-resource-explorer-2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-resource-explorer-2-code-examples-8.md
---

# Resource Explorer examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_resource-explorer-2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Resource Explorer examples using AWS CLI: update-view.

## update-view

<a name="resource-explorer-2_UpdateView_cli_topic"></a>

The following code example shows how to use update-view.

AWS CLI
Example 1: To update the IncludedProperties field for a Resource Explorer view
The following update-view example updates the specified view by adding tags to the optional IncludedProperties. After running this operation, search operations that use this view include information about the tags attached to the resources that appear in the results.

```
aws resource-explorer-2 update-view \
    --included-properties {{Name=tags}} \
    --view-arn {{arn:aws:resource-explorer-2:us-west-2:123456789012:view/My-View/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
Output:

```
{
    "View": {
        "Filters": {
            "FilterString": ""
        },
        "IncludedProperties": [
            {
                "Name": "tags"
            }
        ],
        "LastUpdatedAt": "2022-07-19T17:41:21.710000+00:00",
        "Owner": "123456789012",
        "Scope": "arn:aws:iam::123456789012:root",
        "ViewArn": "arn:aws:resource-explorer-2:us-west-2:123456789012:view/My-EC2-Only-View/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
    }
}
```
Example 2: To update the filters attached to a view
The following update-view example updates the specified view to use a filter that limits results to only resource types that are associated with the Amazon EC2 service.

```
aws resource-explorer-2 update-view \
    --filters FilterString="service:ec2" \
    --view-arn {{arn:aws:resource-explorer-2:us-west-2:123456789012:view/My-View/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
Output:

## update-view (cont. 1)

```
{
    "View": {
    "Filters": {
        "FilterString": "service:ec2"
    },
    "IncludedProperties": [],
    "LastUpdatedAt": "2022-07-19T17:41:21.710000+00:00",
        "Owner": "123456789012",
        "Scope": "arn:aws:iam::123456789012:root",
        "ViewArn": "arn:aws:resource-explorer-2:us-west-2:123456789012:view/My-View/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"
    }
}
```
For more information about views, see [Working with views](https://docs.aws.amazon.com/resource-explorer/latest/userguide/views.html) in the *AWS Resource Explorer Users Guide*.
+  For API details, see [UpdateView](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/resource-explorer-2/update-view.html) in *AWS CLI Command Reference*.
