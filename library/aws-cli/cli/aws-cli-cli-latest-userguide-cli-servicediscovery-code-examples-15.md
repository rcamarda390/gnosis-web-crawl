---
title: "AWS Cloud Map examples using AWS CLI: update-public-dns-namespace"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_servicediscovery_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Cloud Map examples using AWS CLI: update-public-dns-namespace."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-servicediscovery-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-servicediscovery-code-examples-14.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-servicediscovery-code-examples-16.md
---

# AWS Cloud Map examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_servicediscovery_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Cloud Map examples using AWS CLI: update-public-dns-namespace.

## update-public-dns-namespace

<a name="servicediscovery_UpdatePublicDnsNamespace_cli_topic"></a>

The following code example shows how to use update-public-dns-namespace.

AWS CLI
Example 1: To update a public DNS namespace using ID
The following update-public-dns-namespace example updates the description of a public DNS namespace using its ID.

```
aws servicediscovery update-public-dns-namespace \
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
To confirm that the operation succeeded, you can run get-operation.
For more information, see [AWS Cloud Map namespaces](https://docs.aws.amazon.com/cloud-map/latest/dg/working-with-namespaces.html) in the *AWS Cloud Map Developer Guide*.
Example 2: To update a public DNS namespace using ARN
The following update-public-dns-namespace example updates a public DNS namespace using its ARN.

```
aws servicediscovery update-public-dns-namespace \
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
+  For API details, see [UpdatePublicDnsNamespace](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicediscovery/update-public-dns-namespace.html) in *AWS CLI Command Reference*.

## update-service-attributes

<a name="servicediscovery_UpdateServiceAttributes_cli_topic"></a>

The following code example shows how to use update-service-attributes.

AWS CLI
Example 1: To update a service to add an attribute
The following update-service-attributes example updates the specified service to add a service attribute with a key Port and a value 80.

```
aws servicediscovery update-service-attributes \
    --service-id {{srv-abcd1234xmpl5678}} \
    --attributes {{Port=80}}
```
This command produces no output.
For more information, see [AWS Cloud Map services](https://docs.aws.amazon.com/cloud-map/latest/dg/working-with-services.html) in the *AWS Cloud Map Developer Guide*.
Example 2: To update a service attributes using ARN
The following update-service-attributes example updates a service using its ARN to add a service attribute. Specifying the ARN is necessary for adding attributes to services created in namespaces shared with your account.

```
aws servicediscovery update-service-attributes \
    --service-id {{arn:aws:servicediscovery:us-west-2:123456789012:service/srv-abcd1234xmpl5678}} \
    --attributes {{Port=80}}
```
This command produces no output.
For more information, see [AWS Cloud Map services](https://docs.aws.amazon.com/cloud-map/latest/dg/working-with-services.html) and [Shared AWS Cloud Map namespaces](https://docs.aws.amazon.com/cloud-map/latest/dg/sharing-namespaces.html) in the *AWS Cloud Map Developer Guide*.
+  For API details, see [UpdateServiceAttributes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicediscovery/update-service-attributes.html) in *AWS CLI Command Reference*.
