---
title: "MediaStore examples using AWS CLI: describe-container"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_mediastore_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use MediaStore examples using AWS CLI: describe-container."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-mediastore-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-mediastore-code-examples-3.md
---

# MediaStore examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_mediastore_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MediaStore examples using AWS CLI: describe-container.

## describe-container

<a name="mediastore_DescribeContainer_cli_topic"></a>

The following code example shows how to use describe-container.

AWS CLI
To view the details of a container
The following describe-container example displays the details of the specified container.

```
aws mediastore describe-container \
    --container-name {{ExampleContainer}}
```
Output:

```
{
    "Container": {
        "CreationTime": 1563558086,
        "AccessLoggingEnabled": false,
        "ARN": "arn:aws:mediastore:us-west-2:123456789012:container/ExampleContainer",
        "Status": "ACTIVE",
        "Name": "ExampleContainer",
        "Endpoint": "https://aaabbbcccdddee.data.mediastore.us-west-2.amazonaws.com"
    }
}
```
+  For API details, see [DescribeContainer](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/mediastore/describe-container.html) in *AWS CLI Command Reference*.

## get-container-policy

<a name="mediastore_GetContainerPolicy_cli_topic"></a>

The following code example shows how to use get-container-policy.

AWS CLI
To view a container policy
The following get-container-policy example displays the resource-based policy of the specified container.

```
aws mediastore get-container-policy \
    --container-name {{ExampleLiveDemo}}
```
Output:

```
{
    "Policy": "{\"Version\":\"2012-10-17\",\"Statement\":[{\"Sid\":\"PublicReadOverHttps\",\"Effect\":\"Allow\",\"Principal\":{\"AWS\":\"arn:aws:iam::123456789012:root\"},\"Action\":[\"mediastore:GetObject\",\"mediastore:DescribeObject\"],\"Resource\":\"arn:aws:mediastore:us-west-2:123456789012:container/ExampleLiveDemo/\",\"Condition\":{\"Bool\":{\"aws:SecureTransport\":\"true\"}}}]}"
}
```
+  For API details, see [GetContainerPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/mediastore/get-container-policy.html) in *AWS CLI Command Reference*.

## get-cors-policy

<a name="mediastore_GetCorsPolicy_cli_topic"></a>

The following code example shows how to use get-cors-policy.

AWS CLI
To view a CORS policy
The following get-cors-policy example displays the cross-origin resource sharing (CORS) policy that is assigned to the specified container.

```
aws mediastore get-cors-policy \
    --container-name {{ExampleContainer}}
```
Output:

```
{
    "CorsPolicy": [
        {
            "AllowedMethods": [
                "GET",
                "HEAD"
            ],
            "MaxAgeSeconds": 3000,
            "AllowedOrigins": [
                ""
            ],
            "AllowedHeaders": [
                ""
            ]
        }
    ]
}
```
+  For API details, see [GetCorsPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/mediastore/get-cors-policy.html) in *AWS CLI Command Reference*.

## get-lifecycle-policy

<a name="mediastore_GetLifecyclePolicy_cli_topic"></a>

The following code example shows how to use get-lifecycle-policy.

AWS CLI
To view an object lifecycle policy
The following get-lifecycle-policy example displays the object lifecycle policy attached to the specified container.

```
aws mediastore get-lifecycle-policy \
    --container-name {{LiveEvents}}
```
Output:

```
{
    "LifecyclePolicy": "{\"rules\":[{\"definition\":{\"path\":[{\"prefix\":\"Football/\"},{\"prefix\":\"Baseball/\"}],\"days_since_create\":[{\"numeric\":[\">\",28]}]},\"action\":\"EXPIRE\"}]}"
}
```
+  For API details, see [GetLifecyclePolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/mediastore/get-lifecycle-policy.html) in *AWS CLI Command Reference*.
