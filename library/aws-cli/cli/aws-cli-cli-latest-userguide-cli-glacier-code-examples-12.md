---
title: "Amazon Glacier examples using AWS CLI: upload-archive"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_glacier_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Glacier examples using AWS CLI: upload-archive."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-glacier-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-glacier-code-examples-11.md
---

# Amazon Glacier examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_glacier_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Glacier examples using AWS CLI: upload-archive.

## upload-archive

<a name="glacier_UploadArchive_cli_topic"></a>

The following code example shows how to use upload-archive.

AWS CLI
To upload an archive to a vault
The following upload-archive example uploads an archive in the current folder named archive.zip to a vault named my-vault.

```
aws glacier upload{{-}}archive \
    --account-id - \
    --vault-name {{my-vault}} \
    --body {{archive.zip}}
```
Output:

```
{
    "archiveId": "kKB7ymWJVpPSwhGP6ycSOAekp9ZYe_--zM_mw6k76ZFGEIWQX-ybtRDvc2VkPSDtfKmQrj0IRQLSGsNuDp-AJVlu2ccmDSyDUmZwKbwbpAdGATGDiB3hHO0bjbGehXTcApVud_wyDw",
    "checksum": "969fb39823836d81f0cc028195fcdbcbbe76cdde932d4646fa7de5f21e18aa67",
    "location": "/0123456789012/vaults/my-vault/archives/kKB7ymWJVpPSwhGP6ycSOAekp9ZYe_--zM_mw6k76ZFGEIWQX-ybtRDvc2VkPSDtfKmQrj0IRQLSGsNuDp-AJVlu2ccmDSyDUmZwKbwbpAdGATGDiB3hHO0bjbGehXTcApVud_wyDw"
}
```
Amazon Glacier requires an account ID argument when performing operations, but you can use a hyphen to specify the in-use account.
To retrieve an uploaded archive, initiate a retrieval job with the [aws glacier initiate-job](https://docs.aws.amazon.com/cli/latest/reference/glacier/initiate-job.html) command.
For more information, see [Uploading an Archive in Amazon Glacier](https://docs.aws.amazon.com/amazonglacier/latest/dev/uploading-an-archive.html) in the *Amazon Glacier Developer Guide*.
+  For API details, see [UploadArchive](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/glacier/upload-archive.html) in *AWS CLI Command Reference*.

## upload-multipart-part

<a name="glacier_UploadMultipartPart_cli_topic"></a>

The following code example shows how to use upload-multipart-part.

AWS CLI
To upload a part of an archive
The following upload-multipart-part example uploads the first 1 MiB (1024 x 1024 bytes) part of an archive.

```
aws glacier upload-multipart-part \
    --body {{part1}} \
    --range '{{bytes 0-1048575/*}}' \
    {{-}}-account-id - \
    --vault-name {{my-vault}} \
    --upload-id {{19gaRezEXAMPLES6Ry5YYdqthHOC_kGRCT03L9yetr220UmPtBYKk-OssZtLqyFu7sY1_lR7vgFuJV6NtcV5zpsJ}}
```
Output:

```
{
    "checksum": "e1f2a7cd6e047fa606fe2f0280350f69b9f8cfa602097a9a026360a7edc1f553"
}
```
Amazon Glacier requires an account ID argument when performing operations, but you can use a hyphen to specify the in-use account.
The body parameter takes a path to a part file on the local filesystem. The range parameter takes an HTTP content range indicating the bytes that the part occupies in the completed archive. The upload ID is returned by the aws glacier initiate-multipart-upload command and can also be obtained by using aws glacier list-multipart-uploads.
For more information on multipart uploads to Amazon Glacier using the AWS CLI, see [Using Amazon Glacier in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-services-glacier.md) in the *AWS CLI User Guide*.
+  For API details, see [UploadMultipartPart](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/glacier/upload-multipart-part.html) in *AWS CLI Command Reference*.
