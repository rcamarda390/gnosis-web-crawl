---
title: "Amazon IVS examples using AWS CLI: get-playback-key-pair"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ivs_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon IVS examples using AWS CLI: get-playback-key-pair."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ivs-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ivs-code-examples-7.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ivs-code-examples-9.md
---

# Amazon IVS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ivs_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon IVS examples using AWS CLI: get-playback-key-pair.

## get-playback-key-pair

<a name="ivs_GetPlaybackKeyPair_cli_topic"></a>

The following code example shows how to use get-playback-key-pair.

AWS CLI
To get a specified playback key pair
The following get-playback-key-pair example returns the fingerprint of the specified key pair.

```
aws ivs get-playback-key-pair \
    --arn {{arn:aws:ivs:us-west-2:123456789012:playback-key/abcd1234efgh}}
```
Output:

```
{
    "keyPair": {
        "arn": "arn:aws:ivs:us-west-2:123456789012:playback-key/abcd1234efgh",
        "name": "my-playback-key",
        "fingerprint": "0a:1b:2c:ab:cd:ef:34:56:70:b1:b2:71:01:2a:a3:72",
        "tags": {}
    }
}
```
For more information, see [Setting Up Private Channels](https://docs.aws.amazon.com/ivs/latest/userguide//private-channels.html) in the *Amazon Interactive Video Service User Guide*.
+  For API details, see [GetPlaybackKeyPair](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ivs/get-playback-key-pair.html) in *AWS CLI Command Reference*.

## get-playback-restriction-policy

<a name="ivs_GetPlaybackRestrictionPolicy_cli_topic"></a>

The following code example shows how to use get-playback-restriction-policy.

AWS CLI
To get a playback restriction policy's configuration information
The following get-playback-restriction-policy example gets the playback restriciton policy configuration with the specified policy ARN (Amazon Resource Name).

```
aws ivs get-playback-restriction-policy \
    --arn {{"arn:aws:ivs:us-west-2:123456789012:playback-restriction-policy/ABcdef34ghIJ"}}
```
Output:

```
{
    "playbackRestrictionPolicy": {
        "arn": "arn:aws:ivs:us-west-2:123456789012:playback-restriction-policy/ABcdef34ghIJ",
        "allowedCountries": [
            "US",
            "MX"
        ],
        "allowedOrigins": [
            "https://www.website1.com",
            "https://www.website2.com"
        ],
        "enableStrictOriginEnforcement": true,
        "name": "test-playback-restriction-policy",
        "tags": {
            "key1": "value1",
            "key2": "value2"
        }
    }
}
```
For more information, see [Undesired Content and Viewers](https://docs.aws.amazon.com/ivs/latest/LowLatencyUserGuide/undesired-content.html) in the *IVS Low-Latency User Guide*.
+  For API details, see [GetPlaybackRestrictionPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ivs/get-playback-restriction-policy.html) in *AWS CLI Command Reference*.
