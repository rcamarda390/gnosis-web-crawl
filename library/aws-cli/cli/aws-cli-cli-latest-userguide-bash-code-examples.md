---
title: "AWS CLI with Bash script code examples"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/bash_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS CLI with Bash script code examples."
relates_to:
---

# AWS CLI with Bash script code examples

> Source: https://docs.aws.amazon.com/cli/latest/userguide/bash_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS CLI with Bash script code examples.

The code examples in this topic show you how to use the AWS Command Line Interface with Bash script with AWS.

*Basics* are code examples that show you how to perform the essential operations within a service.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

*Scenarios* are code examples that show you how to accomplish specific tasks by calling multiple functions within a service or combined with other AWS services.

Some services contain additional example categories that show how to leverage libraries or functions specific to the service.

## AWS CLI with Bash script code examples (continued 1)

Topics
+ [API Gateway](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-bash-api-gateway-code-examples.md)
+ [Athena](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-bash-athena-code-examples.md)
+ [AWS Batch](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-bash-batch-code-examples.md)
+ [AWS Cloud Map](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-bash-servicediscovery-code-examples.md)
+ [CloudFormation](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-bash-cloudformation-code-examples.md)
+ [CloudFront](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-bash-cloudfront-code-examples.md)
+ [CloudWatch](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-bash-cloudwatch-code-examples.md)
+ [CloudWatch Logs](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-bash-cloudwatch-logs-code-examples.md)
+ [Amazon Cognito Identity Provider](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-bash-cognito-identity-provider-code-examples.md)
+ [AWS Config](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-bash-config-service-code-examples.md)
+ [Connect Customer](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-bash-connect-code-examples.md)
+ [Direct Connect](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-bash-direct-connect-code-examples.md)
+ [Amazon DocumentDB](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-bash-docdb-code-examples.md)
+ [DynamoDB](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-bash-dynamodb-code-examples.md)
+ [Amazon EC2](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-bash-ec2-code-examples.md)
+ [Amazon ECR](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-bash-ecr-code-examples.md)
+ [Amazon ECS](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-bash-ecs-code-examples.md)
+ [Amazon EKS](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-bash-eks-code-examples.md)
+ [Elastic Load Balancing - Version 2](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-bash-elastic-load-balancing-v2-code-examples.md)
+ [ElastiCache](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-bash-elasticache-code-examples.md)
+ [Amazon EMR](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-bash-emr-code-examples.md)
+ [OpenSearch Service](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-bash-opensearch-code-examples.md)
+ [AWS FIS](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-bash-fis-code-examples.md)
+ [AWS Glue](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-bash-glue-code-examples.md)
+ [HealthImaging](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-bash-medical-imaging-code-examples.md)
+ [IAM](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-bash-iam-code-examples.md)
+ [AWS IoT](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-bash-iot-code-examples.md)
+ [AWS KMS](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-bash-kms-code-examples.md)
+ [Lambda](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-bash-lambda-code-examples.md)
+ [Lightsail](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-bash-lightsail-code-examples.md)
+ [Amazon Managed Grafana](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-bash-grafana-code-examples.md)
+ [MediaConnect](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-bash-mediaconnect-code-examples.md)
+ [Amazon MSK](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-bash-kafka-code-examples.md)
+ [Neptune](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-bash-neptune-code-examples.md)
+ [AWS Payment Cryptography](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-bash-payment-cryptography-code-examples.md)
+ [Amazon Pinpoint](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-bash-pinpoint-code-examples.md)
+ [Amazon Polly](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-bash-polly-code-examples.md)
+ [Amazon RDS](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-bash-rds-code-examples.md)
+ [Amazon Redshift](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-bash-redshift-code-examples.md)

## AWS CLI with Bash script code examples (continued 2)

+ [Amazon S3](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-bash-s3-code-examples.md)
+ [SageMaker AI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-bash-sagemaker-code-examples.md)
+ [Secrets Manager](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-bash-secrets-manager-code-examples.md)
+ [Amazon SES](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-bash-ses-code-examples.md)
+ [Amazon SNS](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-bash-sns-code-examples.md)
+ [Step Functions](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-bash-sfn-code-examples.md)
+ [AWS STS](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-bash-sts-code-examples.md)
+ [Support](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-bash-support-code-examples.md)
+ [Systems Manager](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-bash-ssm-code-examples.md)
+ [Amazon Textract](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-bash-textract-code-examples.md)
+ [VPC Lattice](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-bash-vpc-lattice-code-examples.md)
+ [AWS WAFV2](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-bash-wafv2-code-examples.md)
+ [WorkSpaces](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-bash-workspaces-code-examples.md)
