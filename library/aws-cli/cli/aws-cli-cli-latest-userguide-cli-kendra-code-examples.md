---
title: "Amazon Kendra examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_kendra_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Kendra examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-kendra-code-examples-2.md
---

# Amazon Kendra examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_kendra_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Kendra examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with Amazon Kendra.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## create-data-source

<a name="kendra_CreateDataSource_cli_topic"></a>

The following code example shows how to use create-data-source.

AWS CLI
To create an Amazon Kendra data source connector
The following create-data-source example creates and configures an Amazon Kendra data source connector. You can use describe-data-source to view the status of a data source connector, and read any error messages if the status shows a data source connector "FAILED" to completely create.

```
aws kendra create-data-source \
    --name {{"example data source 1"}} \
    --description {{"Example data source 1 for example index 1 contains the first set of example documents"}} \
    --tags '{{[{"Key": "test resources", "Value": "kendra"}, {"Key": "test resources", "Value": "aws"}]}}' \
    --role-arn {{"arn:aws:iam::my-account-id:role/KendraRoleForS3TemplateConfigDataSource"}} \
    --index-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --language-code {{"es"}} \
    --schedule {{"0 0 18 ? * TUE,MON,WED,THU,FRI,SAT *"}} \
    --configuration {{file://s3schemaconfig.json}} \
    --type {{"TEMPLATE"}} \
    --custom-document-enrichment-configuration '{{{"PostExtractionHookConfiguration": {"LambdaArn": "arn:aws:iam::my-account-id:function/my-function-ocr-docs", "S3Bucket": "s3://amzn-s3-demo-bucket/scanned-image-text-example-docs"}, "RoleArn": "arn:aws:iam:my-account-id:role/KendraRoleForCDE"}}}' \
    --vpc-configuration '{{{"SecurityGroupIds": ["sg-1234567890abcdef0"], "SubnetIds": ["subnet-1c234","subnet-2b134"]}}}'
```
Contents of s3schemaconfig.json:

## create-data-source (cont. 1)

```
{
    "TemplateConfiguration": {
        "Template": {
            "connectionConfiguration": {
                "repositoryEndpointMetadata": {
                    "BucketName": "amzn-s3-demo-bucket"
                }
            },
            "repositoryConfigurations": {
                "document": {
                    "fieldMappings": [
                        {
                            "indexFieldName": "_document_title",
                            "indexFieldType": "STRING",
                            "dataSourceFieldName": "title"
                        }
                    ]
                }
            },
            "additionalProperties": {
                "inclusionPatterns": [
                    "*.txt",
                    "*.doc",
                    "*.docx"
                ],
                "inclusionPrefixes": [
                    "PublicExampleDocsFolder"
                ]
            },
            "syncMode": "FULL_CRAWL",
            "type": "S3",
            "version": "1.0.0"
        }
    }
}
```
Output:

```
{
    "Id": "exampledatasource1"
}
```
For more information, see [Getting started with an Amazon Kendra index and data source connector](https://docs.aws.amazon.com/kendra/latest/dg/getting-started.html) in the *Amazon Kendra Developer Guide*.
+  For API details, see [CreateDataSource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/kendra/create-data-source.html) in *AWS CLI Command Reference*.
