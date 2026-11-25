---
title: "Amazon ECR examples using AWS CLI: untag-resource"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecr_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon ECR examples using AWS CLI: untag-resource."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecr-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecr-code-examples-13.md
---

# Amazon ECR examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecr_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon ECR examples using AWS CLI: untag-resource.

## untag-resource

<a name="ecr_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
To untag a repository
The following untag-resource example removes the tag with the key Stage from the hello-world repository.

```
aws ecr untag-resource \
    --resource-arn {{arn:aws:ecr:us-west-2:123456789012:repository/hello-world}} \
    --tag-keys {{Stage}}
```
This command produces no output.
For more information, see [Tagging a private repository in Amazon ECR](https://docs.aws.amazon.com/AmazonECR/latest/userguide/ecr-using-tags.html) in the *Amazon ECR User Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecr/untag-resource.html) in *AWS CLI Command Reference*.

## upload-layer-part

<a name="ecr_UploadLayerPart_cli_topic"></a>

The following code example shows how to use upload-layer-part.

AWS CLI
To upload a layer part
The following upload-layer-part example uploads an image layer part to the layer-test repository.

```
aws ecr upload-layer-part \
    --repository-name {{layer-test}} \
    --upload-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --part-first-byte {{0}} \
    --part-last-byte {{8323314}} \
    --layer-part-blob {{fileb:///var/lib/docker/image/overlay2/layerdb/sha256/ff986b10a018b48074e6d3a68b39aad8ccc002cdad912d4148c0f92b3729323e/layer.b64}}
```
Output:

```
{
    "uploadId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "registryId": "123456789012",
    "lastByteReceived": 8323314,
    "repositoryName": "layer-test"
}
```
For more information, see [Pushing an image to an Amazon ECR private repository](https://docs.aws.amazon.com/AmazonECR/latest/userguide/image-push.html) in the *Amazon ECR User Guide*.
+  For API details, see [UploadLayerPart](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecr/upload-layer-part.html) in *AWS CLI Command Reference*.
