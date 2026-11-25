---
title: "Amazon S3 examples using AWS CLI: upload-part"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon S3 examples using AWS CLI: upload-part."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-44.md
---

# Amazon S3 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon S3 examples using AWS CLI: upload-part.

## upload-part

<a name="s3_UploadPart_cli_topic"></a>

The following code example shows how to use upload-part.

AWS CLI
To upload a part of a multipart upload
The following upload-part example uploads the first part in a multipart upload initiated with the create-multipart-upload command.

```
aws s3api upload-part \
    --bucket {{amzn-s3-demo-bucket}} \
    --key '{{multipart/01}}' \
    --part-number {{1}} \
    --body {{part01}} \
    --upload-id {{"dfRtDYU0WWCCcH43C3WFbkRONycyCpTJJvxu2i5GYkZljF.Yxwh6XG7WfS2vC4to6HiV6Yjlx.cph0gtNBtJ8P3URCSbB7rjxI5iEwVDmgaXZOGgkk5nVTW16HOQ5l0R"}}
```
The body option takes the name or path of a local file for upload (do not use the file:// prefix). The minimum part size is 5 MB. Upload ID is returned by create-multipart-upload and can also be retrieved with list-multipart-uploads. Bucket and key are specified when you create the multipart upload.
Output:

```
{
    "ETag": "\"e868e0f4719e394144ef36531ee6824c\""
}
```
Save the ETag value of each part for later. They are required to complete the multipart upload.
For more information, see [Uploading and copying objects using multipart upload in Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/mpuoverview.html) in the *Amazon S3 User Guide*.
+  For API details, see [UploadPart](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/upload-part.html) in *AWS CLI Command Reference*.

## website

<a name="s3_Website_cli_topic"></a>

The following code example shows how to use website.

AWS CLI
To configure an S3 bucket as a static website
The following website example configures a bucket named amzn-s3-demo-bucket as a static website. The index document option specifies the file in amzn-s3-demo-bucket that visitors will be directed to when they navigate to the website URL. In this case, the bucket is in the us-west-2 region, so the site would appear at http://amzn-s3-demo-bucket.s3-website-us-west-2.amazonaws.com.
All files in the bucket that appear on the static site must be configured to allow visitors to open them. File permissions are configured separately from the bucket website configuration.

```
aws s3 website {{s3://amzn-s3-demo-bucket/}} \
    --index-document {{index.html}} \
    --error-document {{error.html}}
```
This command produces no output.
For information on hosting a static website in Amazon S3, see [Hosting a Static Website](https://docs.aws.amazon.com/AmazonS3/latest/userguide/WebsiteHosting.html) in the *Amazon Simple Storage Service Developer Guide*.
+  For API details, see [Website](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/website.html) in *AWS CLI Command Reference*.
