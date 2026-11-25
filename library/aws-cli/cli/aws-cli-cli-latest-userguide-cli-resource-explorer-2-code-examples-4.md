---
title: "Resource Explorer examples using AWS CLI: get-index"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_resource-explorer-2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Resource Explorer examples using AWS CLI: get-index."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-resource-explorer-2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-resource-explorer-2-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-resource-explorer-2-code-examples-5.md
---

# Resource Explorer examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_resource-explorer-2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Resource Explorer examples using AWS CLI: get-index.

## get-index

<a name="resource-explorer-2_GetIndex_cli_topic"></a>

The following code example shows how to use get-index.

AWS CLI
Example 1: To retrieve the details for a Resource Explorer aggregator index
The following get-index example displays the details for the Resource Explorer index in the specified AWS Region. Because the specified Region contains the aggregator index for the account, the output lists the Regions that replicate data into this Region's index.

```
aws resource-explorer-2 get-index \
    --region {{us-east-1}}
```
Output:

```
{
    "Arn": "arn:aws:resource-explorer-2:us-east-1:123456789012:index/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "CreatedAt": "2022-07-12T18:59:10.503000+00:00",
    "LastUpdatedAt": "2022-07-13T18:41:58.799000+00:00",
    "ReplicatingFrom": [
        "ap-south-1",
        "us-west-2"
    ],
    "State": "ACTIVE",
    "Tags": {},
    "Type": "AGGREGATOR"
}
```
Example 2: To retrieve the details for a Resource Explorer local index
The following get-index example displays the details for the Resource Explorer index in the specified AWS Region. Because the specified Region contains a local index, the output lists the Region to which it replicates data from this Region's index.

```
aws resource-explorer-2 get-index \
    --region {{us-west-2}}
```
Output:

## get-index (cont. 1)

```
{
    "Arn": "arn:aws:resource-explorer-2:us-west-2:123456789012:index/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
    "CreatedAt": "2022-07-12T18:59:10.503000+00:00",
    "LastUpdatedAt": "2022-07-13T18:41:58.799000+00:00",
    "ReplicatingTo": [
        "us-west-2"
    ],
    "State": "ACTIVE",
    "Tags": {},
    "Type": "LOCAL"
}
```
For more information about indexes, see [Checking which AWS Regions have Resource Explorer turned on](https://docs.aws.amazon.com/resource-explorer/latest/userguide/manage-service-check.html) in the *AWS Resource Explorer Users Guide*.
+  For API details, see [GetIndex](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/resource-explorer-2/get-index.html) in *AWS CLI Command Reference*.

## get-view

<a name="resource-explorer-2_GetView_cli_topic"></a>

The following code example shows how to use get-view.

AWS CLI
To retrieve details about a Resource Explorer view
The following get-view example displays the details about a view specified by its ARN.

```
aws resource-explorer-2 get-view \
    --view-arn {{arn:aws:resource-explorer-2:us-west-2:123456789012:view/EC2-Only-View/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "Tags" : {},
    "View" : {
        "Filters" : {
            "FilterString" : "service:ec2"
        },
        "IncludedProperties" : [
            {
                "Name" : "tags"
            }
        ],
        "LastUpdatedAt" : "2022-07-13T21:33:45.249Z",
        "Owner" : "123456789012",
        "Scope" : "arn:aws:iam::123456789012:root",
        "ViewArn" : "arn:aws:resource-explorer-2:us-west-2:123456789012:view/EC2-Only-View/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
    }
}
```
For more information about views, see [Working with views](https://docs.aws.amazon.com/resource-explorer/latest/userguide/views.html) in the *AWS Resource Explorer Users Guide*.
+  For API details, see [GetView](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/resource-explorer-2/get-view.html) in *AWS CLI Command Reference*.
