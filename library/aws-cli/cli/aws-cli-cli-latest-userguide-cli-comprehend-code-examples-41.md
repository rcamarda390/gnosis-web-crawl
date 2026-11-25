---
title: "Amazon Comprehend examples using AWS CLI: put-resource-policy"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_comprehend_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Comprehend examples using AWS CLI: put-resource-policy."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-comprehend-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-comprehend-code-examples-40.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-comprehend-code-examples-42.md
---

# Amazon Comprehend examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_comprehend_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Comprehend examples using AWS CLI: put-resource-policy.

## put-resource-policy

<a name="comprehend_PutResourcePolicy_cli_topic"></a>

The following code example shows how to use put-resource-policy.

AWS CLI
To attach a resource-based policy
The following put-resource-policy example attaches a resource-based policy to a model so that can be imported by another AWS account. The policy is attached to the model in account 123456789111 and allows account 123456789222 import the model.

```
aws comprehend put-resource-policy \
    --resource-arn {{arn:aws:comprehend:us-west-2:123456789111:document-classifier/example-classifier/version/1}} \
    --resource-policy '{{{"Version":"2012-10-17",		 	 	 "Statement":[{"Effect":"Allow","Action":"comprehend:ImportModel","Resource":"*","Principal":{"AWS":["arn:aws:iam::123456789222:root"]}}]}}}'
```
Output:

```
{
    "PolicyRevisionId": "aaa111d069d07afaa2aa3106aEXAMPLE"
}
```
For more information, see [Copying custom models between AWS accounts](https://docs.aws.amazon.com/comprehend/latest/dg/custom-copy.html) in the *Amazon Comprehend Developer Guide*.
+  For API details, see [PutResourcePolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/comprehend/put-resource-policy.html) in *AWS CLI Command Reference*.

## start-document-classification-job

<a name="comprehend_StartDocumentClassificationJob_cli_topic"></a>

The following code example shows how to use start-document-classification-job.

AWS CLI
To start document classification job
The following start-document-classification-job example starts a document classification job with a custom model on all of the files at the address specified by the --input-data-config tag. In this example, the input S3 bucket contains SampleSMStext1.txt, SampleSMStext2.txt, and SampleSMStext3.txt. The model was previously trained on document classifications of spam and non-spam, or, "ham", SMS messages. When the job is complete, output.tar.gz is put at the location specified by the --output-data-config tag. output.tar.gz contains predictions.jsonl which lists the classification of each document. The Json output is printed on one line per file, but is formatted here for readability.

```
aws comprehend start-document-classification-job \
    --job-name {{exampleclassificationjob}} \
    --input-data-config {{"S3Uri=s3://amzn-s3-demo-bucket1INPUT/jobdata/"}} \
    --output-data-config {{"S3Uri=s3://amzn-s3-demo-bucket2/testfolder/"}} \
    --data-access-role-arn {{arn:aws:iam::123456789012:role/service-role/AmazonComprehendServiceRole-example-role}} \
    --document-classifier-arn {{arn:aws:comprehend:us-west-2:123456789012:document-classifier/mymodel/version/12}}
```
Contents of SampleSMStext1.txt:

```
"CONGRATULATIONS! TXT 2155550100 to win $5000"
```
Contents of SampleSMStext2.txt:

```
"Hi, when do you want me to pick you up from practice?"
```
Contents of SampleSMStext3.txt:

```
"Plz send bank account # to 2155550100 to claim prize!!"
```
Output:

```
{
    "JobId": "e758dd56b824aa717ceab551fEXAMPLE",
    "JobArn": "arn:aws:comprehend:us-west-2:123456789012:document-classification-job/e758dd56b824aa717ceab551fEXAMPLE",
    "JobStatus": "SUBMITTED"
}
```
Contents of predictions.jsonl:

## start-document-classification-job (cont. 1)

```
{"File": "SampleSMSText1.txt", "Line": "0", "Classes": [{"Name": "spam", "Score": 0.9999}, {"Name": "ham", "Score": 0.0001}]}
{"File": "SampleSMStext2.txt", "Line": "0", "Classes": [{"Name": "ham", "Score": 0.9994}, {"Name": "spam", "Score": 0.0006}]}
{"File": "SampleSMSText3.txt", "Line": "0", "Classes": [{"Name": "spam", "Score": 0.9999}, {"Name": "ham", "Score": 0.0001}]}
```
For more information, see [Custom Classification](https://docs.aws.amazon.com/comprehend/latest/dg/how-document-classification.html) in the *Amazon Comprehend Developer Guide*.
+  For API details, see [StartDocumentClassificationJob](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/comprehend/start-document-classification-job.html) in *AWS CLI Command Reference*.
