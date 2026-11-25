---
title: "WorkDocs examples using AWS CLI: get-document-path"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_workdocs_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use WorkDocs examples using AWS CLI: get-document-path."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workdocs-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workdocs-code-examples-8.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workdocs-code-examples-10.md
---

# WorkDocs examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_workdocs_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use WorkDocs examples using AWS CLI: get-document-path.

## get-document-path

<a name="workdocs_GetDocumentPath_cli_topic"></a>

The following code example shows how to use get-document-path.

AWS CLI
To retrieve a document's path information
The following get-document-path example retrieves the path information (hierarchy from the root folder) for the specified document, and includes the names of the parent folders.

```
aws workdocs get-document-path \
    --document-id {{d90d93c1fe44bad0c8471e973ebaab339090401a95e777cffa58e977d2983b65}} \
    --fields {{NAME}}
```
Output:

```
{
    "Path": {
        "Components": [
            {
                "Id": "a43d29cbb8e7c4d25cfee8b803a504b0dc63e760b55ad0c611c6b87691eb6ff3",
                "Name": "/"
            },
            {
                "Id": "1ece93e5fe75315c7407c4967918b4fd9da87ddb2a588e67b7fdaf4a98fde678",
                "Name": "Top Level Folder"
            },
            {
                "Id": "d90d93c1fe44bad0c8471e973ebaab339090401a95e777cffa58e977d2983b65",
                "Name": "exampleDoc.docx"
            }
        ]
    }
}
```
+  For API details, see [GetDocumentPath](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workdocs/get-document-path.html) in *AWS CLI Command Reference*.

## get-document-version

<a name="workdocs_GetDocumentVersion_cli_topic"></a>

The following code example shows how to use get-document-version.

AWS CLI
To retrieve version metadata for a specified document
The following get-document-version example retrieves version metadata for the specified document, including a source URL and custom metadata.

```
aws workdocs get-document-version \
    --document-id {{15df51e0335cfcc6a2e4de9dd8be9f22ee40545ad9176f54758dcf903be982d3}} \
    --version-id {{1521672507741-9f7df0ea5dd0b121c4f3564a0c7c0b4da95cd12c635d3c442af337a88e297920}} \
    --fields {{SOURCE}} \
    --include-custom-metadata
```
Output:

```
{
    "Metadata": {
        "Id": "1521672507741-9f7df0ea5dd0b121c4f3564a0c7c0b4da95cd12c635d3c442af337a88e297920",
        "Name": "exampleDoc",
        "ContentType": "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        "Size": 11537,
        "Signature": "1a23456b78901c23d4ef56gh7EXAMPLE",
        "Status": "ACTIVE",
        "CreatedTimestamp": 1521672507.741,
        "ModifiedTimestamp": 1534451113.504,
        "CreatorId": "S-1-1-11-1111111111-2222222222-3333333333-3333&d-926726012c",
        "Source": {
            "ORIGINAL": "https://gb-us-west-2-prod-doc-source.s3.us-west-2.amazonaws.com/15df51e0335cfcc6a2e4de9dd8be9f22ee40545ad9176f54758dcf903be982d3/1521672507741-9f7df0ea5dd0b121c4f3564a0c7c0b4da95cd12c635d3c442af337a88e297920?response-content-disposition=attachment%3B%20filename%2A%3DUTF-8%27%27exampleDoc&X-Amz-Algorithm=AWS1-ABCD-EFG234&X-Amz-Date=20180820T212202Z&X-Amz-SignedHeaders=host&X-Amz-Expires=900&X-Amz-Credential=AKIAIOSFODNN7EXAMPLE%2F20180820%2Fus-west-2%2Fs3%2Faws1_request&X-Amz-Signature=01Ab2c34d567e8f90123g456hi78j901k2345678l901234mno56pqr78EXAMPLE"
        }
    }
}
```
+  For API details, see [GetDocumentVersion](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workdocs/get-document-version.html) in *AWS CLI Command Reference*.
