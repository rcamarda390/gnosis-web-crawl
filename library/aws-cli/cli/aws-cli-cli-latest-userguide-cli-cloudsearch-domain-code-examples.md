---
title: "Amazon CloudSearch examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudsearch-domain_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon CloudSearch examples using AWS CLI."
relates_to:
---

# Amazon CloudSearch examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudsearch-domain_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon CloudSearch examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with Amazon CloudSearch.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

### upload-documents
<a name="cloudsearch-domain_UploadDocuments_cli_topic"></a>

The following code example shows how to use upload-documents.

AWS CLI
To upload documents to an Amazon CloudSearch domain
The following upload-documents example uploads a batch of JSON documents to an Amazon CloudSearch domain.

```
aws cloudsearchdomain upload-documents \
    --endpoint-url {{https://doc-my-domain.us-west-2.cloudsearch.amazonaws.com}} \
    --content-type {{application/json}} \
    --documents {{document-batch.json}}
```
Output:

```
{
    "status": "success",
    "adds": 5000,
    "deletes": 0
}
```
For more information, see [Uploading Data to an Amazon CloudSearch Domain](https://docs.aws.amazon.com/cloudsearch/latest/developerguide/uploading-data.html) in the *Amazon CloudSearch Developer Guide*.
+  For API details, see [UploadDocuments](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudsearchdomain/upload-documents.html) in *AWS CLI Command Reference*.
