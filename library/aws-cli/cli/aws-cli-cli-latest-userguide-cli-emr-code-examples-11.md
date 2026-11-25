---
title: "Amazon EMR examples using AWS CLI: create-cluster (cont. 15)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_emr_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EMR examples using AWS CLI: create-cluster (cont. 15)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-emr-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-emr-code-examples-10.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-emr-code-examples-12.md
---

# Amazon EMR examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_emr_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EMR examples using AWS CLI: create-cluster (cont. 15).

## create-cluster (cont. 15)

```
{
    "ClusterId": "j-1K48XXXXXXHCB",
    "ClusterArn": "arn:aws:elasticmapreduce:us-west-2:123456789012:cluster/j-1K48XXXXXXHCB"
}
```
Example 19: To add Hive steps when creating a cluster
The following create-cluster example adds Hive steps when creating a cluster. Hive steps require parameters Type and Args. Hive steps optional parameters are Name and ActionOnFailure.

```
aws emr create-cluster \
    --steps Type=HIVE,Name='Hive program',ActionOnFailure=CONTINUE,ActionOnFailure=TERMINATE_CLUSTER,Args=[-f,s3://elasticmapreduce/samples/hive-ads/libs/model-build.q,-d,INPUT=s3://elasticmapreduce/samples/hive-ads/tables,-d,OUTPUT=s3://amzn-s3-demo-bucket/hive-ads/output/2014-04-18/11-07-32,-d,LIBS=s3://elasticmapreduce/samples/hive-ads/libs] \
    --applications {{Name=Hive}} \
    --release-label {{emr-5.3.1}} \
    --instance-groups {{InstanceGroupType=MASTER,InstanceCount=1,InstanceType=m4.large}} {{InstanceGroupType=CORE,InstanceCount=2,InstanceType=m4.large}}
```
Output:

```
{
    "ClusterId": "j-1K48XXXXXXHCB",
    "ClusterArn": "arn:aws:elasticmapreduce:us-west-2:123456789012:cluster/j-1K48XXXXXXHCB"
}
```
Example 20: To add Pig steps when creating a cluster
The following create-cluster example adds Pig steps when creating a cluster. Pig steps required parameters are Type and Args. Pig steps optional parameters are Name and ActionOnFailure.

```
aws emr create-cluster \
    --steps Type=PIG,Name='Pig program',ActionOnFailure=CONTINUE,Args=[-f,s3://elasticmapreduce/samples/pig-apache/do-reports2.pig,-p,INPUT=s3://elasticmapreduce/samples/pig-apache/input,-p,OUTPUT=s3://amzn-s3-demo-bucket/pig-apache/output] \
    --applications {{Name=Pig}} \
    --release-label {{emr-5.3.1}} \
    --instance-groups {{InstanceGroupType=MASTER,InstanceCount=1,InstanceType=m4.large}} {{InstanceGroupType=CORE,InstanceCount=2,InstanceType=m4.large}}
```
Output:

## create-cluster (cont. 16)

```
{
    "ClusterId": "j-1K48XXXXXXHCB",
    "ClusterArn": "arn:aws:elasticmapreduce:us-west-2:123456789012:cluster/j-1K48XXXXXXHCB"
}
```
Example 21: To add bootstrap actions
The following create-cluster example runs two bootstrap actions defined as scripts that are stored in Amazon S3.

```
aws emr create-cluster \
    --bootstrap-actions {{Path=s3://amzn-s3-demo-bucket/myscript1,Name=BootstrapAction1,Args=[arg1,arg2]}} {{Path=s3://amzn-s3-demo-bucket/myscript2,Name=BootstrapAction2,Args=[arg1,arg2]}} \
    --release-label {{emr-5.3.1}} \
    --instance-groups {{InstanceGroupType=MASTER,InstanceCount=1,InstanceType=m4.large}} {{InstanceGroupType=CORE,InstanceCount=2,InstanceType=m4.large}} \
    --auto-terminate
```
Output:

```
{
    "ClusterId": "j-1K48XXXXXXHCB",
    "ClusterArn": "arn:aws:elasticmapreduce:us-west-2:123456789012:cluster/j-1K48XXXXXXHCB"
}
```
Example 22: To enable EMRFS consistent view and customize the RetryCount and RetryPeriod settings
The following create-cluster example specifies the retry count and retry period for EMRFS consistent view. The Consistent=true argument is required.

```
aws emr create-cluster \
    --instance-type {{m4.large}} \
    --release-label {{emr-5.9.0}} \
    --emrfs {{Consistent=true,RetryCount=6,RetryPeriod=30}}
```
Output:

```
{
    "ClusterId": "j-1K48XXXXXXHCB",
    "ClusterArn": "arn:aws:elasticmapreduce:us-west-2:123456789012:cluster/j-1K48XXXXXXHCB"
}
```
The following example specifies the same EMRFS configuration as the previous example, using a locally stored JSON configuration file named emrfsconfig.json.

```
aws emr create-cluster \
    --instance-type {{m4.large}} \
    --release-label {{emr-5.9.0}} \
    --emrfs {{file://emrfsconfig.json}}
```
Contents of emrfsconfig.json:

```
{
    "Consistent": true,
    "RetryCount": 6,
    "RetryPeriod": 30
}
```
Output:
