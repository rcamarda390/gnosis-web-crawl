---
title: "Amazon WorkMail examples using AWS CLI: untag-resource"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_workmail_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon WorkMail examples using AWS CLI: untag-resource."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workmail-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workmail-code-examples-9.md
---

# Amazon WorkMail examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_workmail_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon WorkMail examples using AWS CLI: untag-resource.

## untag-resource

<a name="workmail_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
To untag a resource
The following untag-resource example removes the specified tag from the specified Amazon WorkMail organization.

```
aws workmail untag-resource \
    --resource-arn {{arn:aws:workmail:us-west-2:123456789012:organization/m-n1pq2345678r901st2u3vx45x6789yza}} \
    --tag-keys {{"priority"}}
```
This command produces no output.
For more information, see [Tagging an Organization](https://docs.aws.amazon.com/workmail/latest/adminguide/org-tag.html) in the *Amazon WorkMail Administrator Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workmail/untag-resource.html) in *AWS CLI Command Reference*.

## update-mailbox-quota

<a name="workmail_UpdateMailboxQuota_cli_topic"></a>

The following code example shows how to use update-mailbox-quota.

AWS CLI
To update a user's mailbox quota
The following update-mailbox-quota example changes the specified user's mailbox quota.

```
aws workmail update-mailbox-quota \
    --organization-id {{m-n1pq2345678r901st2u3vx45x6789yza}} \
    --user-id {{S-1-1-11-1111111111-2222222222-3333333333-3333}} \
    --mailbox-quota {{40000}}
```
This command produces no output.
For more information, see [Working with users](https://docs.aws.amazon.com/workmail/latest/adminguide/users_overview.html) in the *Amazon WorkMail Administrator Guide*.
+  For API details, see [UpdateMailboxQuota](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workmail/update-mailbox-quota.html) in *AWS CLI Command Reference*.

## update-primary-email-address

<a name="workmail_UpdatePrimaryEmailAddress_cli_topic"></a>

The following code example shows how to use update-primary-email-address.

AWS CLI
To update a primary email address
The following update-primary-email-address example updates the primary email address of the specified entity (user, group, or resource).

```
aws workmail update-primary-email-address \
    --organization-id {{m-d281d0a2fd824be5b6cd3d3ce909fd27}} \
    --entity-id {{S-1-1-11-1111111111-2222222222-3333333333-3333}} \
    --email {{exampleUser2@site.awsapps.com}}
```
This command produces no output.
For more information, see [Editing user details](https://docs.aws.amazon.com/workmail/latest/adminguide/edit_user.html) in the *Amazon WorkMail Administrator Guide*.
+  For API details, see [UpdatePrimaryEmailAddress](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workmail/update-primary-email-address.html) in *AWS CLI Command Reference*.

## update-resource

<a name="workmail_UpdateResource_cli_topic"></a>

The following code example shows how to use update-resource.

AWS CLI
To update a resource
The following update-resource example updates the name of the specified resource.

```
aws workmail update-resource \
    --organization-id {{m-d281d0a2fd824be5b6cd3d3ce909fd27}} \
    --resource-id {{r-7afe0efbade843a58cdc10251fce992c}} \
    --name {{exampleRoom2}}
```
This command produces no output.
For more information, see [Editing resource details](https://docs.aws.amazon.com/workmail/latest/adminguide/edit_resource.html) in the *Amazon WorkMail Administrator Guide*.
+  For API details, see [UpdateResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workmail/update-resource.html) in *AWS CLI Command Reference*.
