---
title: "Image Builder examples using AWS CLI: list-images"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_imagebuilder_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Image Builder examples using AWS CLI: list-images."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-imagebuilder-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-imagebuilder-code-examples-14.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-imagebuilder-code-examples-16.md
---

# Image Builder examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_imagebuilder_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Image Builder examples using AWS CLI: list-images.

## list-images

<a name="imagebuilder_ListImages_cli_topic"></a>

The following code example shows how to use list-images.

AWS CLI
To list images
The following list-images example lists all of the semantic versions you have access to.

```
aws imagebuilder list-images
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "imageVersionList": [
        {
            "arn": "arn:aws:imagebuilder:us-west-2:123456789012:image/mybasicrecipe/2019.12.03",
            "name": "MyBasicRecipe",
            "version": "2019.12.03",
            "platform": "Windows",
            "owner": "123456789012",
            "dateCreated": "2020-02-14T21:29:18.810Z"
        }
    ]
}
```
For more information, see [Manage custom image creation in Image Builder through a repeatable pipeline process](https://docs.aws.amazon.com/imagebuilder/latest/userguide/manage-pipelines.html) in the *EC2 Image Builder Users Guide*.
+  For API details, see [ListImages](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/list-images.html) in *AWS CLI Command Reference*.

## list-infrastructure-configurations

<a name="imagebuilder_ListInfrastructureConfigurations_cli_topic"></a>

The following code example shows how to use list-infrastructure-configurations.

AWS CLI
To list infrastructure configurations
The following list-infrastructure-configurations example lists all of your infrastructure configurations.

```
aws imagebuilder list-infrastructure-configurations
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "infrastructureConfigurationSummaryList": [
        {
            "arn": "arn:aws:imagebuilder:us-west-2:123456789012:infrastructure-configuration/myexampleinfrastructure",
            "name": "MyExampleInfrastructure",
            "description": "An example that will retain instances of failed builds",
            "dateCreated": "2020-02-19T19:11:51.858Z",
            "tags": {}
        },
        {
            "arn": "arn:aws:imagebuilder:us-west-2:123456789012:infrastructure-configuration/infrastructureconfiguration-name-a1b2c3d45678",
            "name": "infrastructureConfiguration-name-a1b2c3d45678",
            "dateCreated": "2019-12-16T18:19:01.038Z",
            "tags": {
                "KeyName": "KeyValue"
            }
        }
    ]
}
```
For more information, see [Manage custom image creation in Image Builder through a repeatable pipeline process](https://docs.aws.amazon.com/imagebuilder/latest/userguide/manage-pipelines.html) in the *EC2 Image Builder Users Guide*.
+  For API details, see [ListInfrastructureConfigurations](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/list-infrastructure-configurations.html) in *AWS CLI Command Reference*.

## list-tags-for-resource

<a name="imagebuilder_ListTagsForResource_cli_topic"></a>

The following code example shows how to use list-tags-for-resource.

AWS CLI
To list tags for a specific resource
The following list-tags-for-resource example lists all of the tags for a specific resource.

```
aws imagebuilder list-tags-for-resource \
    --resource-arn {{arn:aws:imagebuilder:us-west-2:123456789012:image-pipeline/mywindows2016pipeline}}
```
Output:

```
{
    "tags": {
        "KeyName": "KeyValue"
    }
}
```
For more information, see [Manage custom image creation in Image Builder through a repeatable pipeline process](https://docs.aws.amazon.com/imagebuilder/latest/userguide/manage-pipelines.html) in the *EC2 Image Builder Users Guide*.
+  For API details, see [ListTagsForResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/list-tags-for-resource.html) in *AWS CLI Command Reference*.
