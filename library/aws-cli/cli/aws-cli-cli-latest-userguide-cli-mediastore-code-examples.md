---
title: "MediaStore examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_mediastore_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use MediaStore examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-mediastore-code-examples-2.md
---

# MediaStore examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_mediastore_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MediaStore examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with MediaStore.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## create-container

<a name="mediastore_CreateContainer_cli_topic"></a>

The following code example shows how to use create-container.

AWS CLI
To create a container
The following create-container example creates a new, empty container.

```
aws mediastore create-container \
    --container-name {{ExampleContainer}}
```
Output:

```
{
    "Container": {
        "AccessLoggingEnabled": false,
        "CreationTime": 1563557265,
        "Name": "ExampleContainer",
        "Status": "CREATING",
        "ARN": "arn:aws:mediastore:us-west-2:123456789012:container/ExampleContainer"
    }
}
```
+  For API details, see [CreateContainer](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/mediastore/create-container.html) in *AWS CLI Command Reference*.

## delete-container-policy

<a name="mediastore_DeleteContainerPolicy_cli_topic"></a>

The following code example shows how to use delete-container-policy.

AWS CLI
To delete a container policy
The following delete-container-policy example deletes the policy that is assigned to the specified container. When the policy is deleted, AWS Elemental MediaStore automatically assigns the default policy to the container.

```
aws mediastore delete-container-policy \
    --container-name {{LiveEvents}}
```
This command produces no output.
+  For API details, see [DeleteContainerPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/mediastore/delete-container-policy.html) in *AWS CLI Command Reference*.

## delete-container

<a name="mediastore_DeleteContainer_cli_topic"></a>

The following code example shows how to use delete-container.

AWS CLI
To delete a container
The following delete-container example deletes the specified container. You can delete a container only if it has no objects.

```
aws mediastore delete-container \
    --container-name=ExampleLiveDemo
```
This command produces no output.
+  For API details, see [DeleteContainer](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/mediastore/delete-container.html) in *AWS CLI Command Reference*.

## delete-cors-policy

<a name="mediastore_DeleteCorsPolicy_cli_topic"></a>

The following code example shows how to use delete-cors-policy.

AWS CLI
To delete a CORS policy
The following delete-cors-policy example deletes the cross-origin resource sharing (CORS) policy that is assigned to the specified container.

```
aws mediastore delete-cors-policy \
    --container-name {{ExampleContainer}}
```
This command produces no output.
+  For API details, see [DeleteCorsPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/mediastore/delete-cors-policy.html) in *AWS CLI Command Reference*.

## delete-lifecycle-policy

<a name="mediastore_DeleteLifecyclePolicy_cli_topic"></a>

The following code example shows how to use delete-lifecycle-policy.

AWS CLI
To delete an object lifecycle policy
The following delete-lifecycle-policy example deletes the object lifecycle policy attached to the specified container. This change can take up to 20 minutes to take effect.

```
aws mediastore delete-lifecycle-policy \
    --container-name {{LiveEvents}}
```
This command produces no output.
+  For API details, see [DeleteLifecyclePolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/mediastore/delete-lifecycle-policy.html) in *AWS CLI Command Reference*.
