---
title: "AWS Cloud Map examples using AWS CLI: get-service"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_servicediscovery_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Cloud Map examples using AWS CLI: get-service."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-servicediscovery-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-servicediscovery-code-examples-8.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-servicediscovery-code-examples-10.md
---

# AWS Cloud Map examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_servicediscovery_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Cloud Map examples using AWS CLI: get-service.

## get-service

<a name="servicediscovery_GetService_cli_topic"></a>

The following code example shows how to use get-service.

AWS CLI
Example 1: To get the settings of a service
The following get-service example gets the settings of a specified service.

```
aws servicediscovery get-service \
    --id {{srv-abcd1234xmpl5678}}
```
Output:

```
{
    "Service": {
        "Id": "srv-abcd1234xmpl5678",
        "Arn": "arn:aws:servicediscovery:us-west-2:123456789012:service/srv-abcd1234xmpl5678",
        "ResourceOwner": "123456789012",
        "Name": "test-service",
        "NamespaceId": "ns-abcd1234xmpl5678",
        "DnsConfig": {},
        "Type": "HTTP",
        "CreateDate": "2025-08-18T13:53:02.775000-05:00",
        "CreatorRequestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "CreatedByAccount": "123456789012"
    }
}
```
For more information, see [AWS Cloud Map services](https://docs.aws.amazon.com/cloud-map/latest/dg/working-with-services.html) in the *AWS Cloud Map Developer Guide*.
Example 2: To get the settings of a service using ARN
The following get-service example gets the settings of a specified service using its ARN. Specifying the ARN is necessary when retrieving information about a service created in a namespace that is shared with your account. The caller account 123456789111 created the service in a namespace shared by account 123456789012.

```
aws servicediscovery get-service \
    --id {{arn:aws:servicediscovery:us-west-2:123456789012:service/srv-abcd1234xmpl5678}}
```
Output:

## get-service (cont. 1)

```
{
    "Service": {
        "Id": "srv-abcd1234xmpl5678",
        "Arn": "arn:aws:servicediscovery:us-west-2:123456789012:service/srv-abcd1234xmpl5678",
        "ResourceOwner": "123456789012",
        "Name": "test-service",
        "NamespaceId": "ns-abcd1234xmpl5678",
        "DnsConfig": {},
        "Type": "HTTP",
        "CreateDate": "2025-08-18T13:53:02.775000-05:00",
        "CreatorRequestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "CreatedByAccount": "123456789111"
    }
}
```
For more information, see [Creating an AWS Cloud Map service for an application component](https://docs.aws.amazon.com/cloud-map/latest/dg/creating-services.html) and [Shared AWS Cloud Map namespaces](https://docs.aws.amazon.com/cloud-map/latest/dg/sharing-namespaces.html) in the *AWS Cloud Map Developer Guide*.
+  For API details, see [GetService](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicediscovery/get-service.html) in *AWS CLI Command Reference*.

## list-instances

<a name="servicediscovery_ListInstances_cli_topic"></a>

The following code example shows how to use list-instances.

AWS CLI
Example 1: To list service instances
The following list-instances example lists service instances.

```
aws servicediscovery list-instances \
    --service-id {{srv-qzpwvt2tfqcegapy}}
```
Output:

```
{
    "Instances": [
        {
            "Id": "i-06bdabbae60f65a4e",
            "Attributes": {
                "AWS_INSTANCE_IPV4": "172.2.1.3",
                "AWS_INSTANCE_PORT": "808"
            },
            "CreatedByAccount": "123456789012"
        }
    ],
    "ResourceOwner": "123456789012"
}
```
For more information, see [Listing AWS Cloud Map service instances](https://docs.aws.amazon.com/cloud-map/latest/dg/listing-instances.html) in the *AWS Cloud Map Developer Guide*.
Example 2: To list service instances using service ARN
The following list-instances example lists service instances using a service ARN instead of service ID. Specifying an ARN is required when listing instances associated with namespaces that are shared with your account.

```
aws servicediscovery list-instances \
    --service-id {{arn:aws:servicediscovery:us-west-2:123456789012:service/srv-p5zdwlg5uvvzjita}}
```
Output:
