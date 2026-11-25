---
title: "Connect Customer examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_connect_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Connect Customer examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-connect-code-examples-2.md
---

# Connect Customer examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_connect_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Connect Customer examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with Connect Customer.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## create-user

<a name="connect_CreateUser_cli_topic"></a>

The following code example shows how to use create-user.

AWS CLI
To create a user
The following create-user example adds a user with the specified attributes to the specified Amazon Connect instance.

```
aws connect create-user \
    --username {{Mary}} \
    --password {{Pass@Word1}} \
    --identity-info {{FirstName=Mary,LastName=Major}} \
    --phone-config {{PhoneType=DESK_PHONE,AutoAccept=true,AfterContactWorkTimeLimit=60,DeskPhoneNumber=+15555551212}} \
    --security-profile-ids {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}} \
    --routing-profile-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE33333}} \
    --instance-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "UserId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE44444",
    "UserArn": "arn:aws:connect:us-west-2:123456789012:instance/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/agent/a1b2c3d4-5678-90ab-cdef-EXAMPLE44444"
}
```
For more information, see [Add Users](https://docs.aws.amazon.com/connect/latest/adminguide/user-management.html) in the *Amazon Connect Administrator Guide*.
+  For API details, see [CreateUser](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/connect/create-user.html) in *AWS CLI Command Reference*.

## delete-user

<a name="connect_DeleteUser_cli_topic"></a>

The following code example shows how to use delete-user.

AWS CLI
To delete a user
The following delete-user example deletes the specified user from the specified Amazon Connect instance.

```
aws connect delete-user \
    --instance-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --user-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
This command produces no output.
For more information, see [Manage Users](https://docs.aws.amazon.com/connect/latest/adminguide/manage-users.html) in the *Amazon Connect Administrator Guide*.
+  For API details, see [DeleteUser](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/connect/delete-user.html) in *AWS CLI Command Reference*.

## describe-user-hierarchy-group

<a name="connect_DescribeUserHierarchyGroup_cli_topic"></a>

The following code example shows how to use describe-user-hierarchy-group.

AWS CLI
To display the details for a hierarchy group
The following describe-user-hierarchy-group example displays the details for the specified Amazon Connect hierarchy group.

```
aws connect describe-user-hierarchy-group \
    --hierarchy-group-id {{12345678-1111-2222-800e-aaabbb555gg}} \
    --instance-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "HierarchyGroup": {
        "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
        "Arn": "arn:aws:connect:us-west-2:123456789012:instance/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/agent-group/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
        "Name": "Example Corporation",
        "LevelId": "1",
        "HierarchyPath": {
            "LevelOne": {
                "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
                "Arn": "arn:aws:connect:us-west-2:123456789012:instance/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/agent-group/a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
                "Name": "Example Corporation"
            }
        }
    }
}
```
For more information, see [Set Up Agent Hierarchies](https://docs.aws.amazon.com/connect/latest/adminguide/agent-hierarchy.html) in the *Amazon Connect Administrator Guide*.
+  For API details, see [DescribeUserHierarchyGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/connect/describe-user-hierarchy-group.html) in *AWS CLI Command Reference*.
