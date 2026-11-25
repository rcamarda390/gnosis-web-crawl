---
title: "Amazon WorkMail examples using AWS CLI: list-groups"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_workmail_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon WorkMail examples using AWS CLI: list-groups."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workmail-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workmail-code-examples-6.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workmail-code-examples-8.md
---

# Amazon WorkMail examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_workmail_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon WorkMail examples using AWS CLI: list-groups.

## list-groups

<a name="workmail_ListGroups_cli_topic"></a>

The following code example shows how to use list-groups.

AWS CLI
To retrieve a list of groups
The following list-groups example retrieves summaries of the groups in the specified organization.

```
aws workmail list-groups \
    --organization-id {{m-d281d0a2fd824be5b6cd3d3ce909fd27}}
```
Output:

```
{
    "Groups": [
        {
            "Id": "S-1-1-11-1122222222-2222233333-3333334444-4444",
            "Name": "exampleGroup1",
            "State": "DISABLED"
        },
        {
            "Id": "S-4-4-44-1122222222-2222233333-3333334444-4444",
            "Name": "exampleGroup2",
            "State": "ENABLED"
        }
    ]
}
```
For more information, see [Viewing a list of groups](https://docs.aws.amazon.com/workmail/latest/adminguide/display_groups.html) in the *Amazon WorkMail Administrator Guide*.
+  For API details, see [ListGroups](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workmail/list-groups.html) in *AWS CLI Command Reference*.

## list-mailbox-permissions

<a name="workmail_ListMailboxPermissions_cli_topic"></a>

The following code example shows how to use list-mailbox-permissions.

AWS CLI
To retrieve mailbox permissions
The following list-mailbox-permissions example retrieves the mailbox permissions associated with the specified entity's mailbox.

```
aws workmail list-mailbox-permissions \
    --organization-id {{m-d281d0a2fd824be5b6cd3d3ce909fd27}} \
    --entity-id {{S-1-1-11-1111111111-2222222222-3333333333-3333}}
```
Output:

```
{
    "Permissions": [
        {
            "GranteeId": "S-1-1-11-1122222222-2222233333-3333334444-4444",
            "GranteeType": "USER",
            "PermissionValues": [
                "FULL_ACCESS"
            ]
        }
    ]
}
```
For more information, see [Working with mailbox permissions](https://docs.aws.amazon.com/workmail/latest/adminguide/mail_perms_overview.html) in the *Amazon WorkMail Administrator Guide*.
+  For API details, see [ListMailboxPermissions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workmail/list-mailbox-permissions.html) in *AWS CLI Command Reference*.

## list-organizations

<a name="workmail_ListOrganizations_cli_topic"></a>

The following code example shows how to use list-organizations.

AWS CLI
To retrieve a list of organizations
The following list-organizations example retrieves summaries of the customer's organizations.

```
aws workmail list-organizations
```
Output:

```
{
    "OrganizationSummaries": [
        {
            "OrganizationId": "m-d281d0a2fd824be5b6cd3d3ce909fd27",
            "Alias": "exampleAlias",
            "State": "Active"
        }
    ]
}
```
For more information, see [Working with organizations](https://docs.aws.amazon.com/workmail/latest/adminguide/organizations_overview.html) in the *Amazon WorkMail Administrator Guide*.
+  For API details, see [ListOrganizations](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workmail/list-organizations.html) in *AWS CLI Command Reference*.

## list-resource-delegates

<a name="workmail_ListResourceDelegates_cli_topic"></a>

The following code example shows how to use list-resource-delegates.

AWS CLI
To list the delegates for a resource
The following list-resource-delegates example retrieves the delegates associated with the specified resource.

```
aws workmail list-resource-delegates \
    --organization-id {{m-d281d0a2fd824be5b6cd3d3ce909fd27}} \
    --resource-id {{r-68bf2d3b1c0244aab7264c24b9217443}}
```
Output:

```
{
    "Delegates": [
        {
            "Id": "S-1-1-11-1111111111-2222222222-3333333333-3333",
            "Type": "USER"
        }
    ]
}
```
For more information, see [Editing resource details](https://docs.aws.amazon.com/workmail/latest/adminguide/edit_resource.html) in the *Amazon WorkMail Administrator Guide*.
+  For API details, see [ListResourceDelegates](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workmail/list-resource-delegates.html) in *AWS CLI Command Reference*.
