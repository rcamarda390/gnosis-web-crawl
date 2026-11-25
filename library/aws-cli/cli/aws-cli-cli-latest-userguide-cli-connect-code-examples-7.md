---
title: "Connect Customer examples using AWS CLI: update-user-hierarchy"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_connect_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Connect Customer examples using AWS CLI: update-user-hierarchy."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-connect-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-connect-code-examples-6.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-connect-code-examples-8.md
---

# Connect Customer examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_connect_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Connect Customer examples using AWS CLI: update-user-hierarchy.

## update-user-hierarchy

<a name="connect_UpdateUserHierarchy_cli_topic"></a>

The following code example shows how to use update-user-hierarchy.

AWS CLI
To update a user's hierarchy
The following update-user-hierarchy example updates the agent hierarchy for the specified Amazon Connect user.

```
aws connect update-user-hierarchy \
    --hierarchy-group-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}} \
    --user-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE33333}} \
    --instance-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
This command produces no output.
For more information, see [Configure Agent Settings](https://docs.aws.amazon.com/connect/latest/adminguide/configure-agents.html) in the *Amazon Connect Administrator Guide*.
+  For API details, see [UpdateUserHierarchy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/connect/update-user-hierarchy.html) in *AWS CLI Command Reference*.

## update-user-identity-info

<a name="connect_UpdateUserIdentityInfo_cli_topic"></a>

The following code example shows how to use update-user-identity-info.

AWS CLI
To update a user's identity information
The following update-user-identity-info example updates the identity information for the specified Amazon Connect user.

```
aws connect update-user-identity-info \
    --identity-info {{FirstName=Mary,LastName=Major,Email=marym@example.com}} \
    --user-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}} \
    --instance-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
This command produces no output.
For more information, see [Configure Agent Settings](https://docs.aws.amazon.com/connect/latest/adminguide/configure-agents.html) in the *Amazon Connect Administrator Guide*.
+  For API details, see [UpdateUserIdentityInfo](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/connect/update-user-identity-info.html) in *AWS CLI Command Reference*.

## update-user-phone-config

<a name="connect_UpdateUserPhoneConfig_cli_topic"></a>

The following code example shows how to use update-user-phone-config.

AWS CLI
To update a user's phone configuration
The following update-user-phone-config example updates the phone configuration for the specified user.

```
aws connect update-user-phone-config \
    --phone-config {{PhoneType=SOFT_PHONE,AutoAccept=false,AfterContactWorkTimeLimit=60,DeskPhoneNumber=+18005551212}} \
    --user-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}} \
    --instance-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
This command produces no output.
For more information, see [Configure Agent Settings](https://docs.aws.amazon.com/connect/latest/adminguide/configure-agents.html) in the *Amazon Connect Administrator Guide*.
+  For API details, see [UpdateUserPhoneConfig](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/connect/update-user-phone-config.html) in *AWS CLI Command Reference*.

## update-user-routing-profile

<a name="connect_UpdateUserRoutingProfile_cli_topic"></a>

The following code example shows how to use update-user-routing-profile.

AWS CLI
To update a user's routing profile
The following update-user-routing-profile example updates the routing profile for the specified Amazon Connect user.

```
aws connect update-user-routing-profile \
    --routing-profile-id {{12345678-1111-3333-2222-4444EXAMPLE}} \
    --user-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE33333}} \
    --instance-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
This command produces no output.
For more information, see [Configure Agent Settings](https://docs.aws.amazon.com/connect/latest/adminguide/configure-agents.html) in the *Amazon Connect Administrator Guide*.
+  For API details, see [UpdateUserRoutingProfile](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/connect/update-user-routing-profile.html) in *AWS CLI Command Reference*.
