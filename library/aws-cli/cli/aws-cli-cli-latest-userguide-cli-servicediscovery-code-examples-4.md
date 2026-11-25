---
title: "AWS Cloud Map examples using AWS CLI: delete-service"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_servicediscovery_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Cloud Map examples using AWS CLI: delete-service."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-servicediscovery-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-servicediscovery-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-servicediscovery-code-examples-5.md
---

# AWS Cloud Map examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_servicediscovery_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Cloud Map examples using AWS CLI: delete-service.

## delete-service

<a name="servicediscovery_DeleteService_cli_topic"></a>

The following code example shows how to use delete-service.

AWS CLI
Example 1: To delete a service
The following delete-service example deletes a service.

```
aws servicediscovery delete-service \
    --id {{srv-abcd1234xmpl5678}}
```
This command produces no output.
For more information, see [Deleting an AWS Cloud Map service](https://docs.aws.amazon.com/cloud-map/latest/dg/deleting-services.html) in the *AWS Cloud Map Developer Guide*.
Example 2: To delete a service using ARN
The following delete-service example deletes a service using its ARN.

```
aws servicediscovery delete-service \
    --id {{arn:aws:servicediscovery:us-west-2:123456789012:service/srv-abcd1234xmpl5678}}
```
This command produces no output.
For more information, see [Deleting an AWS Cloud Map service](https://docs.aws.amazon.com/cloud-map/latest/dg/deleting-services.html) in the *AWS Cloud Map Developer Guide*.
+  For API details, see [DeleteService](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicediscovery/delete-service.html) in *AWS CLI Command Reference*.

## deregister-instance

<a name="servicediscovery_DeregisterInstance_cli_topic"></a>

The following code example shows how to use deregister-instance.

AWS CLI
Example 1: To deregister a service instance
The following deregister-instance example deregisters a service instance.

```
aws servicediscovery deregister-instance \
    --service-id {{srv-p5zdwlg5uvvzjita}} \
    --instance-id {{myservice-53}}
```
Output:

```
{
    "OperationId": "4yejorelbukcjzpnr6tlmrghsjwpngf4-k98rnaiq"
}
```
To confirm that the operation succeeded, you can run get-operation. For more information, see [get-operation](https://docs.aws.amazon.com/cli/latest/reference/servicediscovery/get-operation.html).
For more information, see [Deregistering service instances](https://docs.aws.amazon.com/cloud-map/latest/dg/deregistering-instances.html) in the *AWS Cloud Map Developer Guide*.
Example 2: To deregister a service instance using service ARN for shared namespaces
The following deregister-instance example deregisters a service instance using a service ARN instead of service ID. Specifying an ARN is required when deregistering instances from services created in namespaces that are shared with your account.

```
aws servicediscovery deregister-instance \
    --service-id {{arn:aws:servicediscovery:us-west-2:123456789012:service/srv-p5zdwlg5uvvzjita}} \
    --instance-id {{web-server-01}}
```
Output:

```
{
    "OperationId": "gv4g5meo7ndmkqjrhpn39wk42xmpl"
}
```
For more information, see [Shared AWS Cloud Map namespaces](https://docs.aws.amazon.com/cloud-map/latest/dg/sharing-namespaces.html) and [Deregistering an AWS Cloud Map service instance](https://docs.aws.amazon.com/cloud-map/latest/dg/deregistering-instances.html) in the *AWS Cloud Map Developer Guide*.
+  For API details, see [DeregisterInstance](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicediscovery/deregister-instance.html) in *AWS CLI Command Reference*.
