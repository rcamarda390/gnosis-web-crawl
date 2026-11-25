---
title: "MediaConnect examples using AWS CLI: list-flows"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_mediaconnect_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use MediaConnect examples using AWS CLI: list-flows."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-mediaconnect-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-mediaconnect-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-mediaconnect-code-examples-5.md
---

# MediaConnect examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_mediaconnect_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MediaConnect examples using AWS CLI: list-flows.

## list-flows

<a name="mediaconnect_ListFlows_cli_topic"></a>

The following code example shows how to use list-flows.

AWS CLI
To view a list of flows
The following list-flows example displays a list of flows.

```
aws mediaconnect list-flows
```
Output:

```
{
    "Flows": [
        {
            "Status": "STANDBY",
            "SourceType": "OWNED",
            "AvailabilityZone": "us-west-2a",
            "Description": "NYC awards show",
            "Name": "AwardsShow",
            "FlowArn": "arn:aws:mediaconnect:us-west-2:123456789012:flow:1-23aBC45dEF67hiJ8-12AbC34DE5fG:AwardsShow"
        },
        {
            "Status": "STANDBY",
            "SourceType": "OWNED",
            "AvailabilityZone": "us-west-2c",
            "Description": "LA basketball game",
            "Name": "BasketballGame",
            "FlowArn": "arn:aws:mediaconnect:us-west-2:123456789012:flow:1-23aBC45dEF67hiJ8-12AbC34DE5fG:BasketballGame"
        }
    ]
}
```
For more information, see [Viewing a List of Flows](https://docs.aws.amazon.com/mediaconnect/latest/ug/flows-view-list.html) in the *AWS Elemental MediaConnect User Guide*.
+  For API details, see [ListFlows](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/mediaconnect/list-flows.html) in *AWS CLI Command Reference*.

## list-tags-for-resource

<a name="mediaconnect_ListTagsForResource_cli_topic"></a>

The following code example shows how to use list-tags-for-resource.

AWS CLI
To list tags for a MediaConnect resource
The following list-tags-for-resource example displays the tag keys and values associated with the specified MediaConnect resource.

```
aws mediaconnect list-tags-for-resource \
    --resource-arn {{arn:aws:mediaconnect:us-west-2:123456789012:flow:1-23aBC45dEF67hiJ8-12AbC34DE5fG:BasketballGame}}
```
Output:

```
{
    "Tags": {
        "region": "west",
        "stage": "prod"
    }
}
```
For more information, see [Tagging AWS Elemental MediaConnect resources](https://docs.aws.amazon.com/mediaconnect/latest/ug/tagging.html) in the *AWS Elemental MediaConnect User Guide*.
+  For API details, see [ListTagsForResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/mediaconnect/list-tags-for-resource.html) in *AWS CLI Command Reference*.

## remove-flow-output

<a name="mediaconnect_RemoveFlowOutput_cli_topic"></a>

The following code example shows how to use remove-flow-output.

AWS CLI
To remove an output from a flow
The following remove-flow-output example removes an output from the specified flow.

```
aws mediaconnect remove-flow-output \
    --flow-arn {{arn:aws:mediaconnect:us-west-2:123456789012:flow:1-23aBC45dEF67hiJ8-12AbC34DE5fG:BaseballGame}} \
    --output-arn {{arn:aws:mediaconnect:us-west-2:123456789012:output:2-3aBC45dEF67hiJ89-c34de5fG678h:NYC}}
```
Output:

```
{
    "FlowArn": "arn:aws:mediaconnect:us-west-2:123456789012:flow:1-23aBC45dEF67hiJ8-12AbC34DE5fG:BaseballGame",
    "OutputArn": "arn:aws:mediaconnect:us-west-2:123456789012:output:2-3aBC45dEF67hiJ89-c34de5fG678h:NYC"
}
```
For more information, see [Removing Outputs from a Flow](https://docs.aws.amazon.com/mediaconnect/latest/ug/outputs-remove.html) in the *AWS Elemental MediaConnect User Guide*.
+  For API details, see [RemoveFlowOutput](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/mediaconnect/remove-flow-output.html) in *AWS CLI Command Reference*.
