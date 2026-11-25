---
title: "Amazon EC2 examples using AWS CLI: get-ebs-default-kms-key-id"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: get-ebs-default-kms-key-id."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-235.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-237.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: get-ebs-default-kms-key-id.

## get-ebs-default-kms-key-id

<a name="ec2_GetEbsDefaultKmsKeyId_cli_topic"></a>

The following code example shows how to use get-ebs-default-kms-key-id.

AWS CLI
To describe your default CMK for EBS encryption
The following get-ebs-default-kms-key-id example describes the default CMK for EBS encryption for your AWS account.

```
aws ec2 get-ebs-default-kms-key-id
```
Output:

```
{
    "KmsKeyId": "alias/aws/ebs"
}
```
The preceding output shows the default CMK for EBS encryption, which is an AWS managed CMK with the alias alias/aws/ebs.
The following output shows a custom CMK for EBS encryption.

```
{
    "KmsKeyId": "arn:aws:kms:us-west-2:123456789012:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Amazon EBS encryption](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-encryption.html) in the *Amazon EBS User Guide*.
+  For API details, see [GetEbsDefaultKmsKeyId](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/get-ebs-default-kms-key-id.html) in *AWS CLI Command Reference*.

## get-ebs-encryption-by-default

<a name="ec2_GetEbsEncryptionByDefault_cli_topic"></a>

The following code example shows how to use get-ebs-encryption-by-default.

AWS CLI
To describe whether EBS encryption by default is enabled
The following get-ebs-encryption-by-default example indicates whether EBS encryption by default is enabled for your AWS account in the current Region.

```
aws ec2 get-ebs-encryption-by-default
```
Output:

```
{
    "EbsEncryptionByDefault": false
}
```
The preceding output indicates that EBS encryption by default is disabled.
The following output indicates that EBS encryption by default is enabled.

```
{
    "EbsEncryptionByDefault": true
}
```
For more information, see [Enable Amazon EBS encryption by default](https://docs.aws.amazon.com/ebs/latest/userguide/encryption-by-default.html) in the *Amazon EBS User Guide*.
+  For API details, see [GetEbsEncryptionByDefault](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/get-ebs-encryption-by-default.html) in *AWS CLI Command Reference*.

## get-flow-logs-integration-template

<a name="ec2_GetFlowLogsIntegrationTemplate_cli_topic"></a>

The following code example shows how to use get-flow-logs-integration-template.

AWS CLI
To create a CloudFormation template to automate the integration of VPC flow logs with Amazon Athena
The following get-flow-logs-integration-template examples create a CloudFormation template to automate the integration of VPC flow logs with Amazon Athena.
Linux command.

```
aws ec2 get-flow-logs-integration-template \
    --flow-log-id {{fl-1234567890abcdef0}} \
    --config-delivery-s3-destination-arn {{arn:aws:s3:::amzn-s3-demo-bucket}} \
    --integrate-services AthenaIntegrations='[{IntegrationResultS3DestinationArn=arn:aws:s3:::amzn-s3-demo-bucket,PartitionLoadFrequency=none,PartitionStartDate=2021-07-21T00:40:00,PartitionEndDate=2021-07-21T00:42:00},{IntegrationResultS3DestinationArn=arn:aws:s3:::amzn-s3-demo-bucket,PartitionLoadFrequency=none,PartitionStartDate=2021-07-21T00:40:00,PartitionEndDate=2021-07-21T00:42:00}]'
```
Windows command.

```
aws ec2 get-flow-logs-integration-template {{^}}
    --flow-log-id {{fl-1234567890abcdef0}} {{^}}
    --config-delivery-s3-destination-arn {{arn:aws:s3:::amzn-s3-demo-bucket}} {{^}}
    --integrate-services {{AthenaIntegrations=[{IntegrationResultS3DestinationArn=arn:aws:s3:::amzn-s3-demo-bucket,PartitionLoadFrequency=none,PartitionStartDate=2021-07-21T00:40:00,PartitionEndDate=2021-07-21T00:42:00},{IntegrationResultS3DestinationArn=arn:aws:s3:::amzn-s3-demo-bucket,PartitionLoadFrequency=none,PartitionStartDate=2021-07-21T00:40:00,PartitionEndDate=2021-07-21T00:42:00}]}}
```
Output:
