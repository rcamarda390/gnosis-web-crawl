---
title: "Using Amazon Glacier in the AWS CLI: Initiate a multipart upload and upload files"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-services-glacier.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Using Amazon Glacier in the AWS CLI: Initiate a multipart upload and upload files."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-services-glacier.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-services-glacier-3.md
---

# Using Amazon Glacier in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-services-glacier.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Using Amazon Glacier in the AWS CLI: Initiate a multipart upload and upload files.

## Initiate a multipart upload and upload files

<a name="cli-services-glacier-initiate"></a>

Create a multipart upload in Amazon Glacier by using the [initiate-multipart-upload](https://docs.aws.amazon.com/cli/latest/reference/glacier/initiate-multipart-upload.html) command.

```
$ aws glacier initiate-multipart-upload --account-id - --archive-description "{{multipart upload test}}" --part-size 1048576 --vault-name {{myvault}}
{
    "uploadId": "19gaRezEXAMPLES6Ry5YYdqthHOC_kGRCT03L9yetr220UmPtBYKk-OssZtLqyFu7sY1_lR7vgFuJV6NtcV5zpsJ",
    "location": "/123456789012/vaults/myvault/multipart-uploads/19gaRezEXAMPLES6Ry5YYdqthHOC_kGRCT03L9yetr220UmPtBYKk-OssZtLqyFu7sY1_lR7vgFuJV6NtcV5zpsJ"
}
```

Amazon Glacier requires the size of each part in bytes (1 MiB in this example), your vault name, and an account ID to configure the multipart upload. The AWS CLI outputs an upload ID when the operation is complete. Save the upload ID to a shell variable for later use.

Linux or macOS

```
$ UPLOADID="{{19gaRezEXAMPLES6Ry5YYdqthHOC_kGRCT03L9yetr220UmPtBYKk-OssZtLqyFu7sY1_lR7vgFuJV6NtcV5zpsJ}}"
```

Windows

```
C:\> set UPLOADID="{{19gaRezEXAMPLES6Ry5YYdqthHOC_kGRCT03L9yetr220UmPtBYKk-OssZtLqyFu7sY1_lR7vgFuJV6NtcV5zpsJ}}"
```

Next, use the [upload-multipart-part](https://docs.aws.amazon.com/cli/latest/reference/glacier/upload-multipart-part.html) command to upload each of the three parts.

## Initiate a multipart upload and upload files (cont. 1)

```
$ aws glacier upload-multipart-part --upload-id $UPLOADID --body {{chunkaa}} --range 'bytes 0-1048575/*' --account-id - --vault-name {{myvault}}
{
    "checksum": "e1f2a7cd6e047fa606fe2f0280350f69b9f8cfa602097a9a026360a7edc1f553"
}
$ aws glacier upload-multipart-part --upload-id $UPLOADID --body {{chunkab}} --range 'bytes 1048576-2097151/*' --account-id - --vault-name {{myvault}}
{
    "checksum": "e1f2a7cd6e047fa606fe2f0280350f69b9f8cfa602097a9a026360a7edc1f553"
}
$ aws glacier upload-multipart-part --upload-id $UPLOADID --body {{chunkac}} --range 'bytes 2097152-3145727/*' --account-id - --vault-name {{myvault}}
{
    "checksum": "e1f2a7cd6e047fa606fe2f0280350f69b9f8cfa602097a9a026360a7edc1f553"
}
```

Note
The previous example uses the dollar sign ($) to reference the contents of the UPLOADID shell variable on Linux. On the Windows command line, use a percent sign (%) on either side of the variable name (for example, %UPLOADID%).

You must specify the byte range of each part when you upload it so that Amazon Glacier can reassemble it in the correct order. Each piece is 1,048,576 bytes, so the first piece occupies bytes 0-1048575, the second 1048576-2097151, and the third 2097152-3145727.
