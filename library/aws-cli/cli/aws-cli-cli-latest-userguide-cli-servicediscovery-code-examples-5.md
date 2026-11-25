---
title: "AWS Cloud Map examples using AWS CLI: discover-instances-revision"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_servicediscovery_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Cloud Map examples using AWS CLI: discover-instances-revision."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-servicediscovery-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-servicediscovery-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-servicediscovery-code-examples-6.md
---

# AWS Cloud Map examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_servicediscovery_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Cloud Map examples using AWS CLI: discover-instances-revision.

## discover-instances-revision

<a name="servicediscovery_DiscoverInstancesRevision_cli_topic"></a>

The following code example shows how to use discover-instances-revision.

AWS CLI
Example 1: To discover the revision of an instance
The following discover-instances-revision example discovers the increasing revision of an instance.

```
aws servicediscovery discover-instances-revision \
    --namespace-name {{example.com}} \
    --service-name {{myservice}}
```
Output:

```
{
    "InstancesRevision": 123456
}
```
For more information, see [AWS Cloud Map service instances](https://docs.aws.amazon.com/cloud-map/latest/dg/working-with-instances.html) in the *AWS Cloud Map Developer Guide*.
Example 2: To discover the revision of instances from a specific owner account
The following discover-instances-revision example discovers the revision of instances from a specific owner account. The owner-account parameter is necessary for instances in namespaces that are shared with your account.

```
aws servicediscovery discover-instances-revision \
    --namespace-name {{shared-namespace}} \
    --service-name {{shared-service}} \
    --owner-account {{123456789111}}
```
Output:

```
{
    "InstancesRevision": 1234567890
}
```
For more information, see [Shared AWS Cloud Map namespaces](https://docs.aws.amazon.com/cloud-map/latest/dg/sharing-namespaces.html) and [AWS Cloud Map service instances](https://docs.aws.amazon.com/cloud-map/latest/dg/working-with-instances.html) in the *AWS Cloud Map Developer Guide*.
+  For API details, see [DiscoverInstancesRevision](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicediscovery/discover-instances-revision.html) in *AWS CLI Command Reference*.

## discover-instances

<a name="servicediscovery_DiscoverInstances_cli_topic"></a>

The following code example shows how to use discover-instances.

AWS CLI
Example 1: To discover registered instances
The following discover-instances example discovers registered instances.

```
aws servicediscovery discover-instances \
    --namespace-name {{example.com}} \
    --service-name {{myservice}} \
    --max-results {{10}} \
    --health-status {{ALL}}
```
Output:

```
{
    "Instances": [
        {
            "InstanceId": "myservice-53",
            "NamespaceName": "example.com",
            "ServiceName": "myservice",
            "HealthStatus": "UNKNOWN",
            "Attributes": {
                "AWS_INSTANCE_IPV4": "172.2.1.3",
                "AWS_INSTANCE_PORT": "808"
            }
        }
    ],
    "InstancesRevision": 85648075627387284
}
```
For more information, see [AWS Cloud Map service instances](https://docs.aws.amazon.com/cloud-map/latest/dg/working-with-instances.html) in the *AWS Cloud Map Developer Guide*.
Example 2: To discover instances from a specific owner account
The following discover-instances example discovers registered instances from a specific owner account. This parameter is necessary to discover instances in namespaces that are shared with your account.

```
aws servicediscovery discover-instances \
    --namespace-name {{shared-namespace}} \
    --service-name {{shared-service}} \
    --owner-account {{123456789111}}
```
Output:

## discover-instances (cont. 1)

```
{
    "Instances": [
        {
            "InstanceId": "shared-instance-1234",
            "NamespaceName": "shared-namespace",
            "ServiceName": "shared-service",
            "HealthStatus": "HEALTHY",
            "Attributes": {
                "AWS_INSTANCE_IPV4": "203.0.113.75",
                "AWS_INSTANCE_PORT": "80"
            }
        }
    ],
    "InstancesRevision": 1234567890
}
```
For more information, see [Shared AWS Cloud Map namespaces](https://docs.aws.amazon.com/cloud-map/latest/dg/sharing-namespaces.html) and [AWS Cloud Map service instances](https://docs.aws.amazon.com/cloud-map/latest/dg/working-with-instances.html) in the *AWS Cloud Map Developer Guide*.
+  For API details, see [DiscoverInstances](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicediscovery/discover-instances.html) in *AWS CLI Command Reference*.
