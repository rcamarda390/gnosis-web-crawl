---
title: "AWS Cloud Map examples using AWS CLI: list-services (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_servicediscovery_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Cloud Map examples using AWS CLI: list-services (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-servicediscovery-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-servicediscovery-code-examples-11.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-servicediscovery-code-examples-13.md
---

# AWS Cloud Map examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_servicediscovery_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Cloud Map examples using AWS CLI: list-services (cont. 1).

## list-services (cont. 1)

```
{
    "Services": [
        {
            "Id": "srv-abcd1234xmpl5678",
            "Arn": "arn:aws:servicediscovery:us-west-2:123456789111:service/srv-abcd1234xmpl5678",
            "ResourceOwner": "123456789111",
            "Name": "shared-service",
            "Type": "HTTP",
            "Description": "Service in shared namespace",
            "DnsConfig": {},
            "CreateDate": "2025-01-13T13:35:21.874000-06:00",
            "CreatedByAccount": "123456789012"
        }
    ]
}
```
For more information, see [Shared AWS Cloud Map namespaces](https://docs.aws.amazon.com/cloud-map/latest/dg/sharing-namespaces.html) and [Listing AWS Cloud Map services in a namespace](https://docs.aws.amazon.com/cloud-map/latest/dg/listing-services.html) in the *AWS Cloud Map Developer Guide*.
+  For API details, see [ListServices](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicediscovery/list-services.html) in *AWS CLI Command Reference*.

## list-tags-for-resource

<a name="servicediscovery_ListTagsForResource_cli_topic"></a>

The following code example shows how to use list-tags-for-resource.

AWS CLI
To list tags associated with the specified resource
The following list-tags-for-resource example lists tags for the specified resource.

```
aws servicediscovery list-tags-for-resource \
    --resource-arn {{arn:aws:servicediscovery:us-west-2:123456789012:namespace/ns-e4anhexample0004}}
```
Output:

```
{
    "Tags": [
        {
            "Key": "Project",
            "Value": "Zeta"
        },
        {
            "Key": "Department",
            "Value": "Engineering"
        }
    ]
}
```
For more information, see [Tagging your AWS Cloud Map resources](https://docs.aws.amazon.com/cloud-map/latest/dg/listing-instances.html) in the *AWS Cloud Map Developer Guide*.
+  For API details, see [ListTagsForResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicediscovery/list-tags-for-resource.html) in *AWS CLI Command Reference*.

## register-instance

<a name="servicediscovery_RegisterInstance_cli_topic"></a>

The following code example shows how to use register-instance.

AWS CLI
Example 1: To register a service instance using service ID
The following register-instance example registers a service instance.

```
aws servicediscovery register-instance \
    --service-id {{srv-p5zdwlg5uvvzjita}} \
    --instance-id {{myservice-53}} \
    --attributes=AWS_INSTANCE_IPV4=172.2.1.3,AWS_INSTANCE_PORT=808
```
Output:

```
{
    "OperationId": "4yejorelbukcjzpnr6tlmrghsjwpngf4-k95yg2u7"
}
```
To confirm that the operation succeeded, you can run get-operation. For more information, see [get-operation](https://docs.aws.amazon.com/cli/latest/reference/servicediscovery/get-operation.html) .
For more information about registering an instance, see [Registering a resource as an AWS Cloud Map service instance](https://docs.aws.amazon.com/cloud-map/latest/dg/registering-instances.html) in the *AWS Cloud Map Developer Guide*.
Example 2: To register a service instance using service ARN
The following register-instance example registers a service instance using a service ARN. Specifying the ARN is required when registering instances in services that are shared with your account.

```
aws servicediscovery register-instance \
    --service-id {{arn:aws:servicediscovery:us-west-2:123456789012:service/srv-p5zdwlg5uvvzjita}} \
    --instance-id {{web-server-01}} \
    --attributes=AWS_INSTANCE_IPV4=203.0.113.15,AWS_INSTANCE_PORT=80
```
Output:

```
{
    "OperationId": "gv4g5meo7ndmkqjrhpn39wk42xmpl"
}
```
For more information about cross-account namespace sharing, see [Shared AWS Cloud Map namespaces](https://docs.aws.amazon.com/cloud-map/latest/dg/sharing-namespaces.html) in the *AWS Cloud Map Developer Guide*.
+  For API details, see [RegisterInstance](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicediscovery/register-instance.html) in *AWS CLI Command Reference*.
