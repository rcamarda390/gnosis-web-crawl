---
title: "Amazon EMR examples using AWS CLI: list-studios"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_emr_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EMR examples using AWS CLI: list-studios."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-emr-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-emr-code-examples-23.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-emr-code-examples-25.md
---

# Amazon EMR examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_emr_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EMR examples using AWS CLI: list-studios.

## list-studios

<a name="emr_ListStudios_cli_topic"></a>

The following code example shows how to use list-studios.

AWS CLI
To list available EMR Studios
The following list-studios example lists the EMR Studios in the AWS account.

```
aws emr list-studios
```
Output:

```
{
    "Studios": [
        {
            "StudioId": "es-XXXXXXX132E0X7R0W7GAS1MVB",
            "Name": "My_EMR_Studio",
            "Url": "https://es-XXXXXXX132E0X7R0W7GAS1MVB.emrstudio-prod.us-west-2.amazonaws.com",
            "AuthMode": "IAM",
            "CreationTime": "2025-10-28T11:09:33.624000-04:00"
        }
    ]
}
```
For more information, see [Monitor, update and delete Amazon EMR Studio resources](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-studio-manage-studio.html) in the *Amazon EMR Management Guide*.
+  For API details, see [ListStudios](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/emr/list-studios.html) in *AWS CLI Command Reference*.

## modify-cluster-attributes

<a name="emr_ModifyClusterAttributes_cli_topic"></a>

The following code example shows how to use modify-cluster-attributes.

AWS CLI
To make a cluster visible to all users
The following modify-cluster-attributes example sets the visibility of an EMR cluster with the ID j-301CDNY0J5XM4 to all users.

```
aws emr modify-cluster-attributes \
    --cluster-id {{j-301CDNY0J5XM4}} \
    --visible-to-all-users
```
This command produces no output.
For more information, see [AWS Identity and Access Management for Amazon EMR](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-plan-access-iam.html) in the *Amazon EMR Management Guide*.
+  For API details, see [ModifyClusterAttributes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/emr/modify-cluster-attributes.html) in *AWS CLI Command Reference*.

## modify-instance-fleet

<a name="emr_ModifyInstanceFleet_cli_topic"></a>

The following code example shows how to use modify-instance-fleet.

AWS CLI
To change the target capacities of an instance fleet
The following modify-instance-fleet example changes the On-Demand and Spot target capacities to 1 for the specified instance fleet.

```
aws emr modify-instance-fleet \
    --cluster-id '{{j-12ABCDEFGHI34JK}}' \
    --instance-fleet InstanceFleetId='if-2ABC4DEFGHIJ4',TargetOnDemandCapacity=1,TargetSpotCapacity=1
```
This command produces no output.
For more information, see [Planning and configuring instance fleets for your Amazon EMR cluster](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-instance-fleet.html) in the *Amazon EMR Management Guide*.
+  For API details, see [ModifyInstanceFleet](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/emr/modify-instance-fleet.html) in *AWS CLI Command Reference*.

## put

<a name="emr_Put_cli_topic"></a>

The following code example shows how to use put.

AWS CLI
To upload a file to the primary node of a cluster
The following put example uploads a file named healthcheck.sh to the master instance in a cluster with the cluster ID j-3SD91U2E1L2QX. The command displays the scp command that it runs, followed by any output from scp.

```
aws emr put \
    --cluster-id {{j-3SD91U2E1L2QX}} \
    --key-pair-file {{~/.ssh/mykey.pem}} \
    --src {{~/scripts/healthcheck.sh}} \
    --dest {{/home/hadoop/bin/healthcheck.sh}}
```
Output:

```
scp -r -o StrictHostKeyChecking=accept-new -i /home/local/user/.ssh/mykey.pem /home/local/user/scripts/healthcheck.sh hadoop@ec2-52-52-41-150.us-west-2.compute.amazonaws.com:/home/hadoop/bin/healthcheck.sh
```
For more information, see [Connect to an Amazon EMR cluster](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-connect-master-node.html) in the *Amazon EMR Management Guide*.
+  For API details, see [Put](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/emr/put.html) in *AWS CLI Command Reference*.
