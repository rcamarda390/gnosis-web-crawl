---
title: "CloudFormation examples using AWS CLI: list-resource-scan-resources"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudformation_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CloudFormation examples using AWS CLI: list-resource-scan-resources."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudformation-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudformation-code-examples-22.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudformation-code-examples-24.md
---

# CloudFormation examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudformation_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CloudFormation examples using AWS CLI: list-resource-scan-resources.

## list-resource-scan-resources

<a name="cloudformation_ListResourceScanResources_cli_topic"></a>

The following code example shows how to use list-resource-scan-resources.

AWS CLI
To list resources from a resource scan
The following list-resource-scan-resources example lists resources from the specified resource scan, filtered by resource identifier.

```
aws cloudformation list-resource-scan-resources \
    --resource-scan-id {{arn:aws:cloudformation:us-west-2:123456789012:resourceScan/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --resource-identifier {{MyApp}}
```
Output:

```
{
    "Resources": [
        {
            "ResourceType": "AWS::EKS::Cluster",
            "ResourceIdentifier": {
                "ClusterName": "MyAppClusterName"
            },
            "ManagedByStack": false
        },
        {
            "ResourceType": "AWS::AutoScaling::AutoScalingGroup",
            "ResourceIdentifier": {
                "AutoScalingGroupName": "MyAppASGName"
            },
            "ManagedByStack": false
        }
    ]
}
```
For more information, see [Create a CloudFormation template from resources scanned with IaC generator](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/iac-generator-create-template-from-scanned-resources.html) in the *AWS CloudFormation User Guide*.
+  For API details, see [ListResourceScanResources](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudformation/list-resource-scan-resources.html) in *AWS CLI Command Reference*.

## list-stack-instances

<a name="cloudformation_ListStackInstances_cli_topic"></a>

The following code example shows how to use list-stack-instances.

AWS CLI
To list instances for a stack
The following list-stack-instances example lists the instances created from the specified stack set.

```
aws cloudformation list-stack-instances \
    --stack-set-name {{enable-config}}
```
The example output includes details about a stack that failed to update due to an error.
Output:

## list-stack-instances (cont. 1)

```
{
    "Summaries": [
        {
            "StackSetId": "enable-config:a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "Region": "us-west-2",
            "Account": "123456789111",
            "StackId": "arn:aws:cloudformation:us-west-2:123456789111:stack/StackSet-enable-config-35a6ac50-d9f8-4084-86e4-7da34d5de4c4/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "Status": "CURRENT"
        },
        {
            "StackSetId": "enable-config:a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "Region": "us-west-2",
            "Account": "123456789012",
            "StackId": "arn:aws:cloudformation:us-west-2:123456789012:stack/StackSet-enable-config-e6cac20f-xmpl-46e9-8314-53e0d4591532/a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
            "Status": "OUTDATED",
            "StatusReason": "ResourceLogicalId:ConfigDeliveryChannel, ResourceType:AWS::Config::DeliveryChannel, ResourceStatusReason:Failed to put delivery channel 'StackSet-enable-config-e6cac20f-xmpl-46e9-8314-53e0d4591532-ConfigDeliveryChannel-1OJWJ7XD59WR0' because the maximum number of delivery channels: 1 is reached. (Service: AmazonConfig; Status Code: 400; Error Code: MaxNumberOfDeliveryChannelsExceededException; Request ID: a1b2c3d4-5678-90ab-cdef-EXAMPLE44444)."
        }
    ]
}
```
For more information, see [StackSets concepts](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-concepts.html) in the *AWS CloudFormation User Guide*.
+  For API details, see [ListStackInstances](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudformation/list-stack-instances.html) in *AWS CLI Command Reference*.

## list-stack-refactor-actions

<a name="cloudformation_ListStackRefactorActions_cli_topic"></a>

The following code example shows how to use list-stack-refactor-actions.

AWS CLI
To list actions for a stack refactor operation
The following list-stack-refactor-actions example lists actions for the stack refactor operation with the specified stack refactor ID.

```
aws cloudformation list-stack-refactor-actions \
    --stack-refactor-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:
