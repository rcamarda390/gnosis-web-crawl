---
title: "Systems Manager examples using AWS CLI: create-patch-baseline (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Systems Manager examples using AWS CLI: create-patch-baseline (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples-6.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples-8.md
---

# Systems Manager examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Systems Manager examples using AWS CLI: create-patch-baseline (cont. 2).

## create-patch-baseline (cont. 2)

```
{
    "Name": "Amazon-Linux-2017.09-Production-Baseline",
    "Description": "My approval rules patch baseline for Amazon Linux 2017.09 instances",
    "OperatingSystem": "AMAZON_LINUX",
    "Tags": [
        {
            "Key": "Environment",
            "Value": "Production"
        }
    ],
    "ApprovalRules": {
        "PatchRules": [
            {
                "ApproveAfterDays": 7,
                "EnableNonSecurity": true,
                "PatchFilterGroup": {
                    "PatchFilters": [
                        {
                            "Key": "SEVERITY",
                            "Values": [
                                "Important",
                                "Critical"
                            ]
                        },
                        {
                            "Key": "CLASSIFICATION",
                            "Values": [
                                "Security",
                                "Bugfix"
                            ]
                        },
                        {
                            "Key": "PRODUCT",
                            "Values": [
                                "AmazonLinux2017.09"
                            ]
                        }
                    ]
                }
            }
        ]
    },
    "Sources": [
        {
            "Name": "My-AL2017.09",
            "Products": [
                "AmazonLinux2017.09"
            ],
            "Configuration": "[amzn-main] \nname=amzn-main-Base\nmirrorlist=http://repo./$awsregion./$awsdomain//$releasever/main/mirror.list //nmirrorlist_expire=300//nmetadata_expire=300 \npriority=10 \nfailovermethod=priority \nfastestmirror_enabled=0 \ngpgcheck=1 \ngpgkey=file:///etc/pki/rpm-gpg/RPM-GPG-KEY-amazon-ga \nenabled=1 \nretries=3 \ntimeout=5\nreport_instanceid=yes"
        }
    ]
}
```
Output:

## create-patch-baseline (cont. 3)

```
{
    "BaselineId": "pb-045f10b4f3EXAMPLE"
}
```
Example 4: To create a patch baseline that specifies approved and rejected patches
The following create-patch-baseline example explicitly specifies patches to approve and reject as exception to the default approval rules.

```
aws ssm create-patch-baseline \
    --name {{"Amazon-Linux-2017.09-Alpha-Baseline"}} \
    --description {{"My custom approve/reject patch baseline for Amazon Linux 2017.09 instances"}} \
    --operating-system {{"AMAZON_LINUX"}} \
    --approved-patches {{"CVE-2018-1234567,example-pkg-EE-2018*.amzn1.noarch"}} \
    --approved-patches-compliance-level {{"HIGH"}} \
    --approved-patches-enable-non-security \
    --tags {{"Key=Environment,Value=Alpha"}}
```
Output:

```
{
    "BaselineId": "pb-045f10b4f3EXAMPLE"
}
```
For more information, see [Create a Custom Patch Baseline](https://docs.aws.amazon.com/systems-manager/latest/userguide/sysman-patch-baseline-console.html) in the *AWS Systems Manager User Guide*.
+  For API details, see [CreatePatchBaseline](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm/create-patch-baseline.html) in *AWS CLI Command Reference*.

## create-resource-data-sync

<a name="ssm_CreateResourceDataSync_cli_topic"></a>

The following code example shows how to use create-resource-data-sync.

AWS CLI
To create a resource data sync
The following create-resource-data-sync example creates a resource data sync.

```
aws ssm create-resource-data-sync \
    --sync-name {{"ssm-resource-data-sync"}} \
    --s3-destination {{"BucketName=ssm-bucket,Prefix=inventory,SyncFormat=JsonSerDe,Region=us-west-2"}}
```
This command produces no output.
For more information, see [Creating a resource data sync for Inventory](https://docs.aws.amazon.com/systems-manager/latest/userguide/inventory-create-resource-data-sync.html) in the *AWS Systems Manager User Guide*.
+  For API details, see [CreateResourceDataSync](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm/create-resource-data-sync.html) in *AWS CLI Command Reference*.
