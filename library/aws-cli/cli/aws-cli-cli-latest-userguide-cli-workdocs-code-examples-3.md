---
title: "WorkDocs examples using AWS CLI: create-notification-subscription"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_workdocs_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use WorkDocs examples using AWS CLI: create-notification-subscription."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workdocs-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workdocs-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workdocs-code-examples-4.md
---

# WorkDocs examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_workdocs_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use WorkDocs examples using AWS CLI: create-notification-subscription.

## create-notification-subscription

<a name="workdocs_CreateNotificationSubscription_cli_topic"></a>

The following code example shows how to use create-notification-subscription.

AWS CLI
To create a notification subscription
The following create-notification-subscription example configures a notification subscription for the specified Amazon WorkDocs organization.

```
aws workdocs create-notification-subscription \
    --organization-id {{d-123456789c}} \
    --protocol {{HTTPS}} \
    --subscription-type {{ALL}} \
    --notification-endpoint {{"https://example.com/example"}}
```
Output:

```
{
    "Subscription": {
        "SubscriptionId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "EndPoint": "https://example.com/example",
        "Protocol": "HTTPS"
    }
}
```
+  For API details, see [CreateNotificationSubscription](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workdocs/create-notification-subscription.html) in *AWS CLI Command Reference*.

## create-user

<a name="workdocs_CreateUser_cli_topic"></a>

The following code example shows how to use create-user.

AWS CLI
To create a new user
The following create-user example creates a new user in a Simple AD or Microsoft AD directory.

```
aws workdocs create-user \
    --organization-id {{d-926726012c}} \
    --username {{exampleUser2}} \
    --email-address {{exampleUser2@site.awsapps.com}} \
    --given-name {{example2Name}} \
    --surname {{example2Surname}} \
    --password {{examplePa$$w0rd}}
```
Output:

```
{
    "User": {
        "Id": "S-1-1-11-1111111111-2222222222-3333333333-3333&d-926726012c",
        "Username": "exampleUser2",
        "EmailAddress": "exampleUser2@site.awsapps.com",
        "GivenName": "example2Name",
        "Surname": "example2Surname",
        "OrganizationId": "d-926726012c",
        "RootFolderId": "35b886cb17198cbd547655e58b025dff0cf34aaed638be52009567e23dc67390",
        "RecycleBinFolderId": "9858c3e9ed4c2460dde9aadb4c69fde998070dd46e5e985bd08ec6169ea249ff",
        "Status": "ACTIVE",
        "Type": "MINIMALUSER",
        "CreatedTimestamp": 1535478836.584,
        "ModifiedTimestamp": 1535478836.584,
        "Storage": {
            "StorageUtilizedInBytes": 0,
            "StorageRule": {
                "StorageAllocatedInBytes": 0,
                "StorageType": "QUOTA"
            }
        }
    }
}
```
+  For API details, see [CreateUser](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workdocs/create-user.html) in *AWS CLI Command Reference*.

## deactivate-user

<a name="workdocs_DeactivateUser_cli_topic"></a>

The following code example shows how to use deactivate-user.

AWS CLI
To deactivate a user
The following deactivate-user example deactivates an active user.

```
aws workdocs deactivate-user \
    --user-id {{"S-1-1-11-1111111111-2222222222-3333333333-3333&d-926726012c"}}
```
This command produces no output.
+  For API details, see [DeactivateUser](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workdocs/deactivate-user.html) in *AWS CLI Command Reference*.

## delete-comment

<a name="workdocs_DeleteComment_cli_topic"></a>

The following code example shows how to use delete-comment.

AWS CLI
To delete a specified comment from a document version
The following delete-comment example deletes the specified comment from the specified document version.

```
aws workdocs delete-comment \
    --document-id {{15df51e0335cfcc6a2e4de9dd8be9f22ee40545ad9176f54758dcf903be982d3}} \
    --version-id {{1521672507741-9f7df0ea5dd0b121c4f3564a0c7c0b4da95cd12c635d3c442af337a88e297920}} \
    --comment-id {{1534799058197-c7f5c84de9115875bbca93e0367bbebac609541d461636b760849b88b1609dd5}}
```
This command produces no output.
+  For API details, see [DeleteComment](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workdocs/delete-comment.html) in *AWS CLI Command Reference*.
