---
title: "AWS Cloud Map examples using AWS CLI: update-instance-custom-health-status"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_servicediscovery_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Cloud Map examples using AWS CLI: update-instance-custom-health-status."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-servicediscovery-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-servicediscovery-code-examples-13.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-servicediscovery-code-examples-15.md
---

# AWS Cloud Map examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_servicediscovery_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Cloud Map examples using AWS CLI: update-instance-custom-health-status.

## update-instance-custom-health-status

<a name="servicediscovery_UpdateInstanceCustomHealthStatus_cli_topic"></a>

The following code example shows how to use update-instance-custom-health-status.

AWS CLI
Example 1: To update a custom health check
The following update-instance-custom-health-status example updates the status of the custom health check for the specified service and example service instance to HEALTHY.

```
aws servicediscovery update-instance-custom-health-status \
    --service-id {{srv-e4anhexample0004}} \
    --instance-id {{example}} \
    --status {{HEALTHY}}
```
This command produces no output.
For more information, see [AWS Cloud Map service health check configuration](https://docs.aws.amazon.com/cloud-map/latest/dg/services-health-checks.html) in the *AWS Cloud Map Developer Guide*.
Example 2: To update a custom health check using service ARN
The following update-instance-custom-health-status example updates the status of the custom health check using a service ARN. The ARN is required when updating health status for instances associated with namespaces that are shared with the your account.

```
aws servicediscovery update-instance-custom-health-status \
    --service-id {{arn:aws:servicediscovery:us-west-2:123456789012:service/srv-p5zdwlg5uvvzjita}} \
    --instance-id {{web-server-01}} \
    --status {{HEALTHY}}
```
This command produces no output.
For more information, see [AWS Cloud Map service health check configuration](https://docs.aws.amazon.com/cloud-map/latest/dg/services-health-checks.html) and [Cross-account AWS Cloud Map namespace sharing](https://docs.aws.amazon.com/cloud-map/latest/dg/sharing-namespaces.html) in the *AWS Cloud Map Developer Guide*.
+  For API details, see [UpdateInstanceCustomHealthStatus](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicediscovery/update-instance-custom-health-status.html) in *AWS CLI Command Reference*.

## update-private-dns-namespace

<a name="servicediscovery_UpdatePrivateDnsNamespace_cli_topic"></a>

The following code example shows how to use update-private-dns-namespace.

AWS CLI
Example 1: To update a private DNS namespace using ID
The following update-private-dns-namespace example updates the description of a private DNS namespace using namespace ID.

```
aws servicediscovery update-private-dns-namespace \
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
Example 2: To update a private DNS namespace using ARN
The following update-private-dns-namespace example updates a private DNS namespace using its ARN.

```
aws servicediscovery update-private-dns-namespace \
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
+  For API details, see [UpdatePrivateDnsNamespace](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicediscovery/update-private-dns-namespace.html) in *AWS CLI Command Reference*.
