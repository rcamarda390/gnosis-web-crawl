---
title: "Storage Gateway examples using AWS CLI: refresh-cache"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_storage-gateway_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Storage Gateway examples using AWS CLI: refresh-cache."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-storage-gateway-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-storage-gateway-code-examples-2.md
---

# Storage Gateway examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_storage-gateway_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Storage Gateway examples using AWS CLI: refresh-cache.

## refresh-cache

<a name="storage-gateway_RefreshCache_cli_topic"></a>

The following code example shows how to use refresh-cache.

AWS CLI
To refresh the file share cache
The following refresh-cache example refreshes the cache for the specified file share.

```
aws storagegateway refresh-cache \
    --file-share-arn {{arn:aws:storagegateway:us-west-2:123456789012:share/share-2FA12345}}
```
Output:

```
{
    "FileShareARN": "arn:aws:storagegateway:us-west-2:123456789012:share/share-2FA12345",
    "NotificationId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Refreshing Amazon S3 bucket object cache](https://docs.aws.amazon.com/filegateway/latest/files3/refresh-cache.html) in the *Amazon S3 File Gateway User Guide*.
+  For API details, see [RefreshCache](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/storagegateway/refresh-cache.html) in *AWS CLI Command Reference*.
