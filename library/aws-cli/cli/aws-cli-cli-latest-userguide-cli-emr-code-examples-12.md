---
title: "Amazon EMR examples using AWS CLI: create-cluster (cont. 17)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_emr_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EMR examples using AWS CLI: create-cluster (cont. 17)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-emr-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-emr-code-examples-11.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-emr-code-examples-13.md
---

# Amazon EMR examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_emr_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EMR examples using AWS CLI: create-cluster (cont. 17).

## create-cluster (cont. 17)

```
{
    "ClusterId": "j-1K48XXXXXXHCB",
    "ClusterArn": "arn:aws:elasticmapreduce:us-west-2:123456789012:cluster/j-1K48XXXXXXHCB"
}
```
Example 23: To create a cluster with Kerberos configured
The following create-cluster examples create a cluster using a security configuration with Kerberos enabled, and establishes Kerberos parameters for the cluster using --kerberos-attributes.
The following command specifies Kerberos attributes for the cluster inline.

```
aws emr create-cluster \
    --instance-type {{m3.xlarge}} \
    --release-label {{emr-5.10.0}} \
    --service-role {{EMR_DefaultRole}} \
    --ec2-attributes {{InstanceProfile=EMR_EC2_DefaultRole}} \
    --security-configuration {{mySecurityConfiguration}} \
    --kerberos-attributes {{Realm=EC2.INTERNAL,KdcAdminPassword=123,CrossRealmTrustPrincipalPassword=123}}
```
Output:

```
{
    "ClusterId": "j-1K48XXXXXXHCB",
    "ClusterArn": "arn:aws:elasticmapreduce:us-west-2:123456789012:cluster/j-1K48XXXXXXHCB"
}
```
The following command specifies the same attributes, but references a locally stored JSON file named kerberos_attributes.json. In this example, the file is saved in the same directory where you run the command. You can also reference a configuration file saved in Amazon S3.

```
aws emr create-cluster \
    --instance-type {{m3.xlarge}} \
    --release-label {{emr-5.10.0}} \
    --service-role {{EMR_DefaultRole}} \
    --ec2-attributes {{InstanceProfile=EMR_EC2_DefaultRole}} \
    --security-configuration {{mySecurityConfiguration}} \
    --kerberos-attributes {{file://kerberos_attributes.json}}
```
Contents of kerberos_attributes.json:

```
{
    "Realm": "EC2.INTERNAL",
    "KdcAdminPassword": "123",
    "CrossRealmTrustPrincipalPassword": "123",
}
```
Output:

## create-cluster (cont. 18)

```
{
    "ClusterId": "j-1K48XXXXXXHCB",
    "ClusterArn": "arn:aws:elasticmapreduce:us-west-2:123456789012:cluster/j-1K48XXXXXXHCB"
}
```
The following create-cluster example creates an Amazon EMR cluster that uses the --instance-groups configuration and has a managed scaling policy.

```
aws emr create-cluster \
    --release-label {{emr-5.30.0}} \
    --service-role {{EMR_DefaultRole}} \
    --ec2-attributes {{InstanceProfile=EMR_EC2_DefaultRole}} \
    --instance-groups {{InstanceGroupType=MASTER,InstanceCount=1,InstanceType=m4.large}} {{InstanceGroupType=CORE,InstanceCount=2,InstanceType=m4.large}} \
    --managed-scaling-policy ComputeLimits='{MinimumCapacityUnits=2,MaximumCapacityUnits=4,UnitType=Instances}'
```
Output:

```
{
    "ClusterId": "j-1K48XXXXXXHCB",
    "ClusterArn": "arn:aws:elasticmapreduce:us-west-2:123456789012:cluster/j-1K48XXXXXXHCB"
}
```
The following create-cluster example creates an Amazon EMR cluster that uses the "--log-encryption-kms-key-id" to define KMS key ID utilized for Log encryption.

```
aws emr create-cluster \
    --release-label {{emr-5.30.0}} \
    --log-uri {{s3://amzn-s3-demo-bucket/myLog}} \
    --log-encryption-kms-key-id {{arn:aws:kms:us-west-2:123456789012:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --instance-groups {{InstanceGroupType=MASTER,InstanceCount=1,InstanceType=m4.large}} {{InstanceGroupType=CORE,InstanceCount=2,InstanceType=m4.large}}
```
Output:

```
{
    "ClusterId": "j-1K48XXXXXXHCB",
    "ClusterArn": "arn:aws:elasticmapreduce:us-west-2:123456789012:cluster/j-1K48XXXXXXHCB"
}
```
The following create-cluster example creates an Amazon EMR cluster that uses the "--placement-group-configs" configuration to place master nodes in a high-availability (HA) cluster within an EC2 placement group using SPREAD placement strategy.
