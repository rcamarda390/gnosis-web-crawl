---
title: "VPC Lattice examples using AWS CLI: delete-service-network"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_vpc-lattice_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use VPC Lattice examples using AWS CLI: delete-service-network."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-vpc-lattice-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-vpc-lattice-code-examples-5.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-vpc-lattice-code-examples-7.md
---

# VPC Lattice examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_vpc-lattice_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VPC Lattice examples using AWS CLI: delete-service-network.

## delete-service-network

<a name="vpc-lattice_DeleteServiceNetwork_cli_topic"></a>

The following code example shows how to use delete-service-network.

AWS CLI
To delete a service network
The following delete-service-network example deletes the specified service network.

```
aws vpc-lattice delete-service-network \
    --service-network-identifier {{sn-080ec7dc93EXAMPLE}}
```
This command produces no output.
For more information, see [Service networks](https://docs.aws.amazon.com/vpc-lattice/latest/ug/service-networks.html) in the *Amazon VPC Lattice User Guide*.
+  For API details, see [DeleteServiceNetwork](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/vpc-lattice/delete-service-network.html) in *AWS CLI Command Reference*.

## delete-service

<a name="vpc-lattice_DeleteService_cli_topic"></a>

The following code example shows how to use delete-service.

AWS CLI
To delete a service
The following delete-service example deletes the specified service.

```
aws vpc-lattice delete-service \
    --service-identifier {{svc-0285b53b2eEXAMPLE}}
```
Output:

```
{
    "arn": "arn:aws:vpc-lattice:us-west-2:123456789012:service/svc-0285b53b2eEXAMPLE",
    "id": "svc-0285b53b2eEXAMPLE",
    "name": "my-lattice-service",
    "status": "DELETE_IN_PROGRESS"
}
```
For more information, see [Services in VPC Lattice](https://docs.aws.amazon.com/vpc-lattice/latest/ug/services.html) in the *Amazon VPC Lattice User Guide*.
+  For API details, see [DeleteService](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/vpc-lattice/delete-service.html) in *AWS CLI Command Reference*.

## delete-target-group

<a name="vpc-lattice_DeleteTargetGroup_cli_topic"></a>

The following code example shows how to use delete-target-group.

AWS CLI
To delete a target group
The following delete-target-group example deletes the specified target group.

```
aws vpc-lattice delete-target-group \
    --target-group-identifier {{tg-0eaa4b9ab4EXAMPLE}}
```
Output:

```
{
    "arn": "arn:aws:vpc-lattice:us-west-2:123456789012:targetgroup/tg-0eaa4b9ab4EXAMPLE",
    "id": "tg-0eaa4b9ab4EXAMPLE",
    "status": "DELETE_IN_PROGRESS"
}
```
For more information, see [Target groups](https://docs.aws.amazon.com/vpc-lattice/latest/ug/target-groups.html) in the *Amazon VPC Lattice User Guide*.
+  For API details, see [DeleteTargetGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/vpc-lattice/delete-target-group.html) in *AWS CLI Command Reference*.

## deregister-targets

<a name="vpc-lattice_DeregisterTargets_cli_topic"></a>

The following code example shows how to use deregister-targets.

AWS CLI
To deregister a target
The following deregister-targets example deregisters the specified target from the specified target group.

```
aws vpc-lattice deregister-targets \
    --targets {{id=i-07dd579bc5EXAMPLE}} \
    --target-group-identifier {{tg-0eaa4b9ab4EXAMPLE}}
```
Output:

```
{
    "successful": [
        {
            "id": "i-07dd579bc5EXAMPLE",
            "port": 443
        }
    ],
    "unsuccessful": []
}
```
For more information, see [Register targets](https://docs.aws.amazon.com/vpc-lattice/latest/ug/register-targets.html) in the *Amazon VPC Lattice User Guide*.
+  For API details, see [DeregisterTargets](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/vpc-lattice/deregister-targets.html) in *AWS CLI Command Reference*.
