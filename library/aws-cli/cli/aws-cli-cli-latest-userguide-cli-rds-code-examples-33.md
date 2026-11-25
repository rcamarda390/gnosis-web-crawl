---
title: "Amazon RDS examples using AWS CLI: deregister-db-proxy-targets"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon RDS examples using AWS CLI: deregister-db-proxy-targets."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-32.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-34.md
---

# Amazon RDS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon RDS examples using AWS CLI: deregister-db-proxy-targets.

## deregister-db-proxy-targets

<a name="rds_DeregisterDbProxyTargets_cli_topic"></a>

The following code example shows how to use deregister-db-proxy-targets.

AWS CLI
To deregister a DB proxy target from database target group
The following deregister-db-proxy-targets example removes the association between the proxy proxyExample and its target.

```
aws rds deregister-db-proxy-targets \
    --db-proxy-name {{proxyExample}} \
    --db-instance-identifiers {{database-1}}
```
This command produces no output.
For more information, see [Deleting an RDS Proxy](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-proxy-deleting.html) in the *Amazon RDS User Guide* and [Deleting an RDS Proxy](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/rds-proxy-deleting.html) in the *Amazon Aurora User Guide*.
+  For API details, see [DeregisterDbProxyTargets](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/deregister-db-proxy-targets.html) in *AWS CLI Command Reference*.

## describe-account-attributes

<a name="rds_DescribeAccountAttributes_cli_topic"></a>

The following code example shows how to use describe-account-attributes.

AWS CLI
To describe account attributes
The following describe-account-attributes example retrieves the attributes for the current AWS account.

```
aws rds describe-account-attributes
```
Output:

## describe-account-attributes (cont. 1)

```
{
    "AccountQuotas": [
        {
            "Max": 40,
            "Used": 4,
            "AccountQuotaName": "DBInstances"
        },
        {
            "Max": 40,
            "Used": 0,
            "AccountQuotaName": "ReservedDBInstances"
        },
        {
            "Max": 100000,
            "Used": 40,
            "AccountQuotaName": "AllocatedStorage"
        },
        {
            "Max": 25,
            "Used": 0,
            "AccountQuotaName": "DBSecurityGroups"
        },
        {
            "Max": 20,
            "Used": 0,
            "AccountQuotaName": "AuthorizationsPerDBSecurityGroup"
        },
        {
            "Max": 50,
            "Used": 1,
            "AccountQuotaName": "DBParameterGroups"
        },
        {
            "Max": 100,
            "Used": 3,
            "AccountQuotaName": "ManualSnapshots"
        },
        {
            "Max": 20,
            "Used": 0,
            "AccountQuotaName": "EventSubscriptions"
        },
        {
            "Max": 50,
            "Used": 1,
            "AccountQuotaName": "DBSubnetGroups"
        },
        {
            "Max": 20,
            "Used": 1,
            "AccountQuotaName": "OptionGroups"
        },
        {
            "Max": 20,
            "Used": 6,
            "AccountQuotaName": "SubnetsPerDBSubnetGroup"
        },
        {
            "Max": 5,
            "Used": 0,
            "AccountQuotaName": "ReadReplicasPerMaster"
        },
        {
            "Max": 40,
            "Used": 1,
            "AccountQuotaName": "DBClusters"
        },
        {
            "Max": 50,
            "Used": 0,
            "AccountQuotaName": "DBClusterParameterGroups"
        },
        {
            "Max": 5,
            "Used": 0,
            "AccountQuotaName": "DBClusterRoles"
        }
    ]
}
```

## describe-account-attributes (cont. 2)

For more information, see [Quotas and constraints for Amazon RDS](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/CHAP_Limits.html) in the *Amazon RDS User Guide*.
+  For API details, see [DescribeAccountAttributes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/describe-account-attributes.html) in *AWS CLI Command Reference*.

## describe-blue-green-deployments

<a name="rds_DescribeBlueGreenDeployments_cli_topic"></a>

The following code example shows how to use describe-blue-green-deployments.

AWS CLI
Example 1: To describe a blue/green deployment of an RDS DB instance after creation completes
The following describe-blue-green-deployments example retrieves the details of a blue/green deployment after creation completes.

```
aws rds describe-blue-green-deployments \
    --blue-green-deployment-identifier {{bgd-v53303651eexfake}}
```
Output:
