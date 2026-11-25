---
title: "AWS IoT Greengrass examples using AWS CLI: list-subscription-definitions (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_greengrass_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT Greengrass examples using AWS CLI: list-subscription-definitions (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-greengrass-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-greengrass-code-examples-41.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-greengrass-code-examples-43.md
---

# AWS IoT Greengrass examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_greengrass_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT Greengrass examples using AWS CLI: list-subscription-definitions (cont. 2).

## list-subscription-definitions (cont. 2)

For more information, see [Overview of the AWS IoT Greengrass group object model](https://docs.aws.amazon.com/greengrass/v1/developerguide/deployments.html#api-overview) in the *AWS IoT Greengrass Version 1 Developer Guide*.
+  For API details, see [ListSubscriptionDefinitions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/greengrass/list-subscription-definitions.html) in *AWS CLI Command Reference*.

## list-tags-for-resource

<a name="greengrass_ListTagsForResource_cli_topic"></a>

The following code example shows how to use list-tags-for-resource.

AWS CLI
To list the tags attached to a resource
The following list-tags-for-resource example lists the tags and their values that are attached to the specified resource.

```
aws greengrass list-tags-for-resource \
    --resource-arn {{"arn:aws:greengrass:us-west-2:123456789012:/greengrass/definition/resources/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}}
```
Output:

```
{
    "tags": {
        "ResourceSubType": "USB",
        "ResourceType": "Device"
    }
}
```
For more information, see [Tagging your AWS IoT Greengrass resources](https://docs.aws.amazon.com/greengrass/v1/developerguide/tagging.html) in the *AWS IoT Greengrass Version 1 Developer Guide*.
+  For API details, see [ListTagsForResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/greengrass/list-tags-for-resource.html) in *AWS CLI Command Reference*.

## reset-deployments

<a name="greengrass_ResetDeployments_cli_topic"></a>

The following code example shows how to use reset-deployments.

AWS CLI
To clean up deployment information for a Greengrass group
The following reset-deployments example cleans up deployment information for the specified Greengrass group. When you add the --force option, the deployment information is reset without waiting for the core device to respond.

```
aws greengrass reset-deployments \
    --group-id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}} \
    --force
```
Output:

```
{
    "DeploymentArn": "arn:aws:greengrass:us-west-2:123456789012:/greengrass/groups/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/deployments/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
    "DeploymentId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"
}
```
For more information, see [Reset deployments](https://docs.aws.amazon.com/greengrass/v1/developerguide/reset-deployments-scenario.html) in the *AWS IoT Greengrass Developer Guide*.
+  For API details, see [ResetDeployments](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/greengrass/reset-deployments.html) in *AWS CLI Command Reference*.

## start-bulk-deployment

<a name="greengrass_StartBulkDeployment_cli_topic"></a>

The following code example shows how to use start-bulk-deployment.

AWS CLI
To start a bulk deployment operation
The following start-bulk-deployment example starts a bulk deployment operation, using a file stored in an S3 bucket to specify the groups to be deployed.

```
aws greengrass start-bulk-deployment \
    --cli-input-json "{\"InputFileUri\":\"https://gg-group-deployment1.s3-us-west-2.amazonaws.com/MyBulkDeploymentInputFile.txt\", \"ExecutionRoleArn\":\"arn:aws:iam::123456789012:role/ggCreateDeploymentRole\",\"AmznClientToken\":\"yourAmazonClientToken\"}"
```
Output:

```
{
    "BulkDeploymentArn": "arn:aws:greengrass:us-west-2:123456789012:/greengrass/bulk/deployments/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "BulkDeploymentId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Create bulk deployments for groups](https://docs.aws.amazon.com/greengrass/v1/developerguide/bulk-deploy-cli.html) in the *AWS IoT Greengrass Developer Guide*.
+  For API details, see [StartBulkDeployment](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/greengrass/start-bulk-deployment.html) in *AWS CLI Command Reference*.
