---
title: "Amazon RDS examples using AWS CLI: remove-source-identifier-from-subscription"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon RDS examples using AWS CLI: remove-source-identifier-from-subscription."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-86.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-88.md
---

# Amazon RDS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon RDS examples using AWS CLI: remove-source-identifier-from-subscription.

## remove-source-identifier-from-subscription

<a name="rds_RemoveSourceIdentifierFromSubscription_cli_topic"></a>

The following code example shows how to use remove-source-identifier-from-subscription.

AWS CLI
To remove a source identifier from a subscription
The following remove-source-identifier-from-subscription example removes the specified source identifier from an existing subscription.

```
aws rds remove-source-identifier-from-subscription \
    --subscription-name {{my-instance-events}} \
    --source-identifier {{test-instance-repl}}
```
Output:

```
{
    "EventSubscription": {
        "EventSubscriptionArn": "arn:aws:rds:us-west-2:123456789012:es:my-instance-events",
        "SubscriptionCreationTime": "Tue Jul 31 23:22:01 UTC 2018",
        "EventCategoriesList": [
            "backup",
            "recovery"
        ],
        "SnsTopicArn": "arn:aws:sns:us-west-2:123456789012:interesting-events",
        "Status": "modifying",
        "CustSubscriptionId": "my-instance-events",
        "CustomerAwsId": "123456789012",
        "SourceIdsList": [
            "test-instance"
        ],
        "SourceType": "db-instance",
        "Enabled": false
    }
}
```
For more information, see [Modifying an Amazon RDS event notification subscription](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Events.Modifying.html) in the *Amazon RDS User Guide*.
+  For API details, see [RemoveSourceIdentifierFromSubscription](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/remove-source-identifier-from-subscription.html) in *AWS CLI Command Reference*.

## remove-tags-from-resource

<a name="rds_RemoveTagsFromResource_cli_topic"></a>

The following code example shows how to use remove-tags-from-resource.

AWS CLI
To remove tags from a resource
The following remove-tags-from-resource example removes tags from a resource.

```
aws rds remove-tags-from-resource \
    --resource-name {{arn:aws:rds:us-west-2:123456789012:db:mydbinstance}} \
    --tag-keys {{Name}} {{Environment}}
```
This command produces no output.
For more information, see [Tagging Amazon RDS resources](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Tagging.html) in the *Amazon RDS User Guide* and [Tagging Amazon RDS resources](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_Tagging.html) in the *Amazon Aurora User Guide*.
+  For API details, see [RemoveTagsFromResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/remove-tags-from-resource.html) in *AWS CLI Command Reference*.
