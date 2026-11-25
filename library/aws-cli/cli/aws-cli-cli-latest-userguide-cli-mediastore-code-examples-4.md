---
title: "MediaStore examples using AWS CLI: put-cors-policy"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_mediastore_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use MediaStore examples using AWS CLI: put-cors-policy."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-mediastore-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-mediastore-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-mediastore-code-examples-5.md
---

# MediaStore examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_mediastore_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MediaStore examples using AWS CLI: put-cors-policy.

## put-cors-policy

<a name="mediastore_PutCorsPolicy_cli_topic"></a>

The following code example shows how to use put-cors-policy.

AWS CLI
Example 1: To add a CORS policy
The following put-cors-policy example adds a cross-origin resource sharing (CORS) policy to the specified container. The contents of the CORS policy are in the file named corsPolicy.json.

```
aws mediastore put-cors-policy \
    --container-name {{ExampleContainer}} \
    --cors-policy {{file://corsPolicy.json}}
```
Contents of corsPolicy.json:

```
[
    {
        "AllowedOrigins": [
            "https://www.example.com"
        ],
        "AllowedMethods": [
            "GET",
            "HEAD"
        ],
        "AllowedHeaders": [
            "*"
        ],
        "MaxAgeSeconds": 3000
    }
]
```
This command produces no output.
Example 2: To edit a CORS policy
The following put-cors-policy example updates the cross-origin resource sharing (CORS) policy that is assigned to the specified container. The contents of the updated CORS policy are in the file named corsPolicy2.json.
+  For API details, see [PutCorsPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/mediastore/put-cors-policy.html) in *AWS CLI Command Reference*.

## put-lifecycle-policy

<a name="mediastore_PutLifecyclePolicy_cli_topic"></a>

The following code example shows how to use put-lifecycle-policy.

AWS CLI
To create an object lifecycle policy
The following put-lifecycle-policy example attaches an object lifecycle policy to the specified container. This enables you to specify how long the service should store objects in your container. MediaStore deletes objects in the container once they reach their expiration date, as indicated in the policy, which is in the file named ExampleLifecyclePolicy.json.

```
aws mediastore put-lifecycle-policy \
    --container-name {{ExampleContainer}} \
    --lifecycle-policy {{file://ExampleLifecyclePolicy.json}}
```
Contents of ExampleLifecyclePolicy.json:

```
{
    "rules": [
        {
            "definition": {
                "path": [
                    {"prefix": "Football/"},
                    {"prefix": "Baseball/"}
                ],
                "days_since_create": [
                    {"numeric": [">", 28]}
                ]
            },
            "action": "EXPIRE"
        }
    ]
}
```
This command produces no output.
+  For API details, see [PutLifecyclePolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/mediastore/put-lifecycle-policy.html) in *AWS CLI Command Reference*.

## start-access-logging

<a name="mediastore_StartAccessLogging_cli_topic"></a>

The following code example shows how to use start-access-logging.

AWS CLI
To enable access logging on a container
The following start-access-logging example enable access logging on the specified container.

```
aws mediastore start-access-logging \
    --container-name {{LiveEvents}}
```
This command produces no output.
+  For API details, see [StartAccessLogging](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/mediastore/start-access-logging.html) in *AWS CLI Command Reference*.

## stop-access-logging

<a name="mediastore_StopAccessLogging_cli_topic"></a>

The following code example shows how to use stop-access-logging.

AWS CLI
To disable access logging on a container
The following stop-access-logging example disables access logging on the specified container.

```
aws mediastore stop-access-logging \
    --container-name {{LiveEvents}}
```
This command produces no output.
+  For API details, see [StopAccessLogging](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/mediastore/stop-access-logging.html) in *AWS CLI Command Reference*.
