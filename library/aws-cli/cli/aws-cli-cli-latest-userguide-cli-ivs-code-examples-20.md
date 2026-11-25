---
title: "Amazon IVS examples using AWS CLI: update-playback-restriction-policy"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ivs_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon IVS examples using AWS CLI: update-playback-restriction-policy."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ivs-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ivs-code-examples-19.md
---

# Amazon IVS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ivs_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon IVS examples using AWS CLI: update-playback-restriction-policy.

## update-playback-restriction-policy

<a name="ivs_UpdatePlaybackRestrictionPolicy_cli_topic"></a>

The following code example shows how to use update-playback-restriction-policy.

AWS CLI
To update a playback restriction policy
The following update-playback-restriction-policy example updates the playback restriction policy with the specified policy ARN to disable strict origin enforcement. This does not affect an ongoing stream of the associated channel; you must stop and restart the stream for the changes to take effect.

```
aws ivs update-playback-restriction-policy \
    --arn {{"arn:aws:ivs:us-west-2:123456789012:playback-restriction-policy/ABcdef34ghIJ"}} \
    --no-enable-strict-origin-enforcement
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
        "enableStrictOriginEnforcement": false,
        "name": "test-playback-restriction-policy",
        "tags": {
            "key1": "value1",
            "key2": "value2"
        }
    }
}
```
For more information, see [Undesired Content and Viewers](https://docs.aws.amazon.com/ivs/latest/LowLatencyUserGuide/undesired-content.html) in the *IVS Low-Latency User Guide*.
+  For API details, see [UpdatePlaybackRestrictionPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ivs/update-playback-restriction-policy.html) in *AWS CLI Command Reference*.
