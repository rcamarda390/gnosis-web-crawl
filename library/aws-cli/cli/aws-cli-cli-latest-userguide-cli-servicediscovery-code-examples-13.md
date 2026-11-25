---
title: "AWS Cloud Map examples using AWS CLI: tag-resource"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_servicediscovery_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Cloud Map examples using AWS CLI: tag-resource."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-servicediscovery-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-servicediscovery-code-examples-12.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-servicediscovery-code-examples-14.md
---

# AWS Cloud Map examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_servicediscovery_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Cloud Map examples using AWS CLI: tag-resource.

## tag-resource

<a name="servicediscovery_TagResource_cli_topic"></a>

The following code example shows how to use tag-resource.

AWS CLI
To associate tags with the specified resource
The following tag-resource example associates a Department tag with the value Engineering with the specified namespace.

```
aws servicediscovery tag-resource \
    --resource-arn {{arn:aws:servicediscovery:us-west-2:123456789012:namespace/ns-e4anhexample0004}} \
    --tags {{Key=Department,Value=Engineering}}
```
This command produces no output.
For more information, see [Tagging your AWS Cloud Map resources](https://docs.aws.amazon.com/cloud-map/latest/dg/listing-instances.html) in the *AWS Cloud Map Developer Guide*.
+  For API details, see [TagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicediscovery/tag-resource.html) in *AWS CLI Command Reference*.

## untag-resource

<a name="servicediscovery_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
To remove tags from the specified resource
The following untag-resource example removes a Department tag from the specified namespace.

```
aws servicediscovery untag-resource \
    --resource-arn {{arn:aws:servicediscovery:us-west-2:123456789012:namespace/ns-e4anhexample0004}} \
    --tag-keys {{Department}}
```
This command produces no output.
For more information, see [Tagging your AWS Cloud Map resources](https://docs.aws.amazon.com/cloud-map/latest/dg/listing-instances.html) in the *AWS Cloud Map Developer Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicediscovery/untag-resource.html) in *AWS CLI Command Reference*.

## update-http-namespace

<a name="servicediscovery_UpdateHttpNamespace_cli_topic"></a>

The following code example shows how to use update-http-namespace.

AWS CLI
Example 1: To update an HTTP namespace
The following update-http-namespace example updates the specified HTTP namespace's description.

```
aws servicediscovery update-http-namespace \
    --id {{ns-abcd1234xmpl5678}} \
    --updater-request-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --namespace Description="The updated namespace description."
```
Output:

```
{
    "OperationId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
To confirm that the operation succeeded, you can run get-operation. For more information, see [get-operation](https://docs.aws.amazon.com/cli/latest/reference/servicediscovery/get-operation.html) .
For more information, see [AWS Cloud Map namespaces](https://docs.aws.amazon.com/cloud-map/latest/dg/working-with-namespaces.html) in the *AWS Cloud Map Developer Guide*.
Example 2: To update an HTTP namespace using ARN
The following update-http-namespace example updates the specified HTTP namespace using its ARN.

```
aws servicediscovery update-http-namespace \
    --id {{arn:aws:servicediscovery:us-west-2:123456789012:namespace/ns-abcd1234xmpl5678}} \
    --updater-request-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --namespace Description="The updated namespace description."
```
Output:

```
{
    "OperationId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [AWS Cloud Map namespaces](https://docs.aws.amazon.com/cloud-map/latest/dg/working-with-namespaces.html) in the *AWS Cloud Map Developer Guide*.
+  For API details, see [UpdateHttpNamespace](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicediscovery/update-http-namespace.html) in *AWS CLI Command Reference*.
