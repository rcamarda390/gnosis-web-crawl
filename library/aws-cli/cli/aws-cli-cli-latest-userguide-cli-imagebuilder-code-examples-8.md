---
title: "Image Builder examples using AWS CLI: get-image-policy"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_imagebuilder_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Image Builder examples using AWS CLI: get-image-policy."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-imagebuilder-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-imagebuilder-code-examples-7.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-imagebuilder-code-examples-9.md
---

# Image Builder examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_imagebuilder_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Image Builder examples using AWS CLI: get-image-policy.

## get-image-policy

<a name="imagebuilder_GetImagePolicy_cli_topic"></a>

The following code example shows how to use get-image-policy.

AWS CLI
To get image policy details
The following get-image-policy example lists the details of an image policy by specifying its ARN.

```
aws imagebuilder get-image-policy \
    --image-arn {{arn:aws:imagebuilder:us-west-2:123456789012:image/my-example-image/2019.12.03/1}}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "policy": "{ \"Version\": \"2012-10-17\", \"Statement\": [ { \"Effect\": \"Allow\", \"Principal\": { \"AWS\": [ \"123456789012\" ] }, \"Action\": [ \"imagebuilder:GetImage\", \"imagebuilder:ListImages\" ], \"Resource\": [ \"arn:aws:imagebuilder:us-west-2:123456789012:image/my-example-image/2019.12.03/1\" ] } ] }"
}
```
For more information, see [Manage custom image creation in Image Builder through a repeatable pipeline process](https://docs.aws.amazon.com/imagebuilder/latest/userguide/manage-pipelines.html) in the *EC2 Image Builder Users Guide*.
+  For API details, see [GetImagePolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/get-image-policy.html) in *AWS CLI Command Reference*.

## get-image-recipe-policy

<a name="imagebuilder_GetImageRecipePolicy_cli_topic"></a>

The following code example shows how to use get-image-recipe-policy.

AWS CLI
To get image recipe policy details
The following get-image-recipe-policy example lists the details of an image recipe policy by specifying its ARN.

```
aws imagebuilder get-image-recipe-policy \
    --image-recipe-arn {{arn:aws:imagebuilder:us-west-2:123456789012:image-recipe/my-example-image-recipe/2019.12.03/1}}
```
Output:

```
{
    "policy": "{ \"Version\": \"2012-10-17\", \"Statement\": [ { \"Effect\": \"Allow\", \"Principal\": { \"AWS\": [ \"123456789012\" ] }, \"Action\": [ \"imagebuilder:GetImageRecipe\", \"imagebuilder:ListImageRecipes\" ], \"Resource\": [ \"arn:aws:imagebuilder:us-west-2:123456789012:image-recipe/my-example-image-recipe/2019.12.03/1\" ] } ] }"
}
```
For more information, see [Manage custom image creation in Image Builder through a repeatable pipeline process](https://docs.aws.amazon.com/imagebuilder/latest/userguide/manage-pipelines.html) in the *EC2 Image Builder Users Guide*.
+  For API details, see [GetImageRecipePolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/get-image-recipe-policy.html) in *AWS CLI Command Reference*.

## get-image

<a name="imagebuilder_GetImage_cli_topic"></a>

The following code example shows how to use get-image.

AWS CLI
To get image details
The following get-image example lists the details of an image by specifying its ARN.

```
aws imagebuilder get-image \
    --image-build-version-arn {{arn:aws:imagebuilder:us-west-2:123456789012:image/mybasicrecipe/2019.12.03/1}}
```
Output:
