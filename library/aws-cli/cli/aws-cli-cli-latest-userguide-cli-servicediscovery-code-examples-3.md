---
title: "AWS Cloud Map examples using AWS CLI: delete-namespace"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_servicediscovery_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Cloud Map examples using AWS CLI: delete-namespace."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-servicediscovery-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-servicediscovery-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-servicediscovery-code-examples-4.md
---

# AWS Cloud Map examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_servicediscovery_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Cloud Map examples using AWS CLI: delete-namespace.

## delete-namespace

<a name="servicediscovery_DeleteNamespace_cli_topic"></a>

The following code example shows how to use delete-namespace.

AWS CLI
Example 1: To delete a namespace
The following delete-namespace example deletes a namespace.

```
aws servicediscovery delete-namespace \
    --id {{ns-abcd1234xmpl5678}}
```
Output:

```
{
    "OperationId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
To confirm that the operation succeeded, you can run get-operation. For more information, see [get-operation](https://docs.aws.amazon.com/cli/latest/reference/servicediscovery/get-operation.html) .
For more information, see [Deleting an AWS Cloud Map namespace](https://docs.aws.amazon.com/cloud-map/latest/dg/deleting-namespaces.html) in the *AWS Cloud Map Developer Guide*.
Example 2: To delete a namespace using namespace ARN
The following delete-namespace example deletes a namespace using its ARN.

```
aws servicediscovery delete-namespace \
    --id {{arn:aws:servicediscovery:us-west-2:123456789012:namespace/ns-abcd1234xmpl5678}}
```
Output:

```
{
    "OperationId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Deleting an AWS Cloud Map namespace](https://docs.aws.amazon.com/cloud-map/latest/dg/deleting-namespaces.html) in the *AWS Cloud Map Developer Guide*.
+  For API details, see [DeleteNamespace](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicediscovery/delete-namespace.html) in *AWS CLI Command Reference*.

## delete-service-attributes

<a name="servicediscovery_DeleteServiceAttributes_cli_topic"></a>

The following code example shows how to use delete-service-attributes.

AWS CLI
Example 1: To delete a service attribute
The following delete-service-attributes example deletes a service attribute with the key Port that is associated with the specified service.

```
aws servicediscovery delete-service-attributes \
    --service-id {{srv-abcd1234xmpl5678}} \
    --attributes {{Port}}
```
This command produces no output.
For more information, see [AWS Cloud Map services](https://docs.aws.amazon.com/cloud-map/latest/dg/working-with-services.html) in the *AWS Cloud Map Developer Guide*.
Example 2: To delete a service attribute using ARN
The following delete-service-attributes example deletes a service attribute using the service ARN. Specifying the ARN is necessary for deleting attributes associated with services created in namespaces shared with your account.

```
aws servicediscovery delete-service-attributes \
    --service-id {{arn:aws:servicediscovery:us-west-2:123456789012:service/srv-abcd1234xmpl5678}} \
    --attributes {{Port}}
```
This command produces no output.
For more information, see [AWS Cloud Map services](https://docs.aws.amazon.com/cloud-map/latest/dg/working-with-services.html) and [Shared AWS Cloud Map namespaces](https://docs.aws.amazon.com/cloud-map/latest/dg/sharing-namespaces.html) in the *AWS Cloud Map Developer Guide*.
+  For API details, see [DeleteServiceAttributes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicediscovery/delete-service-attributes.html) in *AWS CLI Command Reference*.
