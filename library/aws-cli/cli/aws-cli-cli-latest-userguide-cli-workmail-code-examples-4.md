---
title: "Amazon WorkMail examples using AWS CLI: describe-group"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_workmail_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon WorkMail examples using AWS CLI: describe-group."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workmail-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workmail-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workmail-code-examples-5.md
---

# Amazon WorkMail examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_workmail_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon WorkMail examples using AWS CLI: describe-group.

## describe-group

<a name="workmail_DescribeGroup_cli_topic"></a>

The following code example shows how to use describe-group.

AWS CLI
To retrieve information for a group
The following describe-group example retrieves information about the specified group.

```
aws workmail describe-group \
    --organization-id {{m-d281d0a2fd824be5b6cd3d3ce909fd27}} \
    --group-id {{S-1-1-11-1122222222-2222233333-3333334444-4444}}
```
Output:

```
{
    "GroupId": "S-1-1-11-1122222222-2222233333-3333334444-4444",
    "Name": "exampleGroup1",
    "State": "ENABLED"
}
```
For more information, see [Working with groups](https://docs.aws.amazon.com/workmail/latest/adminguide/groups_overview.html) in the *Amazon WorkMail Administrator Guide*.
+  For API details, see [DescribeGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workmail/describe-group.html) in *AWS CLI Command Reference*.

## describe-organization

<a name="workmail_DescribeOrganization_cli_topic"></a>

The following code example shows how to use describe-organization.

AWS CLI
To retrieve information for an organization
The following describe-organization example retrieves information for the specified Amazon WorkMail organization.

```
aws workmail describe-organization \
    --organization-id {{m-d281d0a2fd824be5b6cd3d3ce909fd27}}
```
Output:

```
{
    "OrganizationId": "m-d281d0a2fd824be5b6cd3d3ce909fd27",
    "Alias": "alias",
    "State": "Active",
    "DirectoryId": "d-926726012c",
    "DirectoryType": "VpcDirectory",
    "DefaultMailDomain": "site.awsapps.com",
    "CompletedDate": 1522693605.468,
    "ARN": "arn:aws:workmail:us-west-2:123456789012:organization/m-n1pq2345678r901st2u3vx45x6789yza"
}
```
For more information, see [Working with Organizations](https://docs.aws.amazon.com/workmail/latest/adminguide/organizations_overview.html) in the *Amazon WorkMail Administrator Guide*.
+  For API details, see [DescribeOrganization](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workmail/describe-organization.html) in *AWS CLI Command Reference*.

## describe-resource

<a name="workmail_DescribeResource_cli_topic"></a>

The following code example shows how to use describe-resource.

AWS CLI
To retrieve information for a resource
The following describe-resource example retrieves information about the specified resource.

```
aws workmail describe-resource \
    --organization-id {{m-d281d0a2fd824be5b6cd3d3ce909fd27}} \
    --resource-id {{r-7afe0efbade843a58cdc10251fce992c}}
```
Output:

```
{
    "ResourceId": "r-7afe0efbade843a58cdc10251fce992c",
    "Name": "exampleRoom1",
    "Type": "ROOM",
    "BookingOptions": {
        "AutoAcceptRequests": true,
        "AutoDeclineRecurringRequests": false,
        "AutoDeclineConflictingRequests": true
    },
    "State": "ENABLED"
}
```
For more information, see [Working with resources](https://docs.aws.amazon.com/workmail/latest/adminguide/resources_overview.html) in the *Amazon WorkMail Administrator Guide*.
+  For API details, see [DescribeResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workmail/describe-resource.html) in *AWS CLI Command Reference*.

## describe-user

<a name="workmail_DescribeUser_cli_topic"></a>

The following code example shows how to use describe-user.

AWS CLI
To retrieve user information
The following describe-user example retrieves information about the specified user.

```
aws workmail describe-user \
    --organization-id {{m-d281d0a2fd824be5b6cd3d3ce909fd27}} \
    --user-id {{S-1-1-11-1111111111-2222222222-3333333333-3333}}
```
Output:

```
{
    "UserId": "S-1-1-11-1111111111-2222222222-3333333333-3333",
    "Name": "exampleUser1",
    "Email": "exampleUser1@site.awsapps.com",
    "DisplayName": "",
    "State": "ENABLED",
    "UserRole": "USER",
    "EnabledDate": 1532459261.827
}
```
For more information, see [Working with users](https://docs.aws.amazon.com/workmail/latest/adminguide/users_overview.html) in the *Amazon WorkMail Administrator Guide*.
+  For API details, see [DescribeUser](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workmail/describe-user.html) in *AWS CLI Command Reference*.
