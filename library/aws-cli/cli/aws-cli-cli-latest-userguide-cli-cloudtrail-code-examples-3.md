---
title: "CloudTrail examples using AWS CLI: list-public-keys"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudtrail_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CloudTrail examples using AWS CLI: list-public-keys."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudtrail-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudtrail-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudtrail-code-examples-4.md
---

# CloudTrail examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudtrail_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CloudTrail examples using AWS CLI: list-public-keys.

## list-public-keys

<a name="cloudtrail_ListPublicKeys_cli_topic"></a>

The following code example shows how to use list-public-keys.

AWS CLI
To list all public keys for a trail
The following list-public-keys example returns all public keys whose private keys were used to sign the digest files within the specified time range.

```
aws cloudtrail list-public-keys \
    --start-time {{2016-01-01T20:30:00.000Z}}
```
Output:

```
{
    "PublicKeyList": [
        {
            "ValidityStartTime": 1453076702.0,
            "ValidityEndTime": 1455668702.0,
            "Value": "MIIBCgKCAQEAlSS3cl92HDycr/MTj0moOhas8habjrraXw+KzlWF0axSI2tcF+3iJ9BKQAVSKxGwxwu3m0wG3J+kUl1xboEcEPHYoIYMbgfSw7KGnuDKwkLzsQWhUJ0cIbOHASox1vv/5fNXkrHhGbDCHeVXm804c83nvHUEFYThr1PfyP/8HwrCtR3FX5OANtQCP61C1nJtSSkC8JSQUOrIP4CuwJjc+4WGDk+BGH5m9iuiAKkipEHWmUl8/P7XpfpWQuk4h8g3pXZOrNXr08lbh4d39svj7UqdhvOXoBISp9t/EXYuePGEtBdrKD9Dz+VHwyUPtBQvYr9BnkF88qBnaPNhS44rzwIDAQAB",
            "Fingerprint": "7f3f401420072e50a65a141430817ab3"
        }
    ]
}
```
For more information, see [Validating CloudTrail log file integrity with the AWS CLI](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-log-file-validation-cli.html) in the *AWS CloudTrail User Guide*.
+  For API details, see [ListPublicKeys](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudtrail/list-public-keys.html) in *AWS CLI Command Reference*.

## list-tags

<a name="cloudtrail_ListTags_cli_topic"></a>

The following code example shows how to use list-tags.

AWS CLI
To list the tags for a trail
The following list-tags example lists the tags for Trail1 and Trail2.

```
aws cloudtrail list-tags \
    --resource-id-list {{arn:aws:cloudtrail:us-west-2:123456789012:trail/Trail1}} {{arn:aws:cloudtrail:us-west-2:123456789012:trail/Trail2}}
```
Output:

```
{
    "ResourceTagList": [
        {
            "ResourceId": "arn:aws:cloudtrail:us-west-2:123456789012:trail/Trail1",
            "TagsList": [
                {
                    "Value": "Alice",
                    "Key": "name"
                },
                {
                    "Value": "us",
                    "Key": "location"
                }
            ]
        },
        {
            "ResourceId": "arn:aws:cloudtrail:us-west-2:123456789012:trail/Trail2",
            "TagsList": [
                {
                    "Value": "Bob",
                    "Key": "name"
                }
            ]
        }
    ]
}
```
For more information, see [Managing trails with the AWS CLI](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-additional-cli-commands.html) in the *AWS CloudTrail User Guide*.
+  For API details, see [ListTags](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudtrail/list-tags.html) in *AWS CLI Command Reference*.

## lookup-events

<a name="cloudtrail_LookupEvents_cli_topic"></a>

The following code example shows how to use lookup-events.

AWS CLI
To look up events for a trail
The following lookup-events example looks up API activity events by the attribute EventName.

```
aws cloudtrail lookup-events \
    --lookup-attributes {{AttributeKey=EventName,AttributeValue=ConsoleLogin}}
```
Output:
