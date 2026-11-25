---
title: "Accessing Amazon SNS in the AWS CLI: Delete a topic"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-services-sns.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Accessing Amazon SNS in the AWS CLI: Delete a topic."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-services-sns.md
---

# Accessing Amazon SNS in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-services-sns.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Accessing Amazon SNS in the AWS CLI: Delete a topic.

## Delete a topic

<a name="cli-delete-sns-topic"></a>

To delete a topic, run the [sns delete-topic](https://docs.aws.amazon.com/cli/latest/reference/sns/delete-topic.html) command.

```
$ aws sns delete-topic --topic-arn arn:aws:sns:us-west-2:123456789012:my-topic
```

To verify that AWS successfully deleted the topic, use the [sns list-topics](https://docs.aws.amazon.com/cli/latest/reference/sns/list-topics.html) command to confirm that the topic no longer appears in the list.

```
$ aws sns list-topics
```
