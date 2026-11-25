---
title: "Using IAM in the AWS CLI: Attaching an IAM managed policy to a user"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-services-iam.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Using IAM in the AWS CLI: Attaching an IAM managed policy to a user."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-services-iam.md
---

# Using IAM in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-services-iam.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Using IAM in the AWS CLI: Attaching an IAM managed policy to a user.

## Attaching an IAM managed policy to a user

<a name="cli-services-iam-policy"></a>

The policy in this example provides the user with "Power User Access".

To attach an IAM managed policy to a user

1. Determine the Amazon Resource Name (ARN) of the policy to attach. The following command uses list-policies to find the ARN of the policy with the name PowerUserAccess. It then stores that ARN in an environment variable.

   ```
   $ export {{POLICYARN}}=$(aws iam list-policies --query 'Policies[?PolicyName==`PowerUserAccess`].{ARN:Arn}' --output text)       ~
   $ echo ${{POLICYARN}}
   arn:aws:iam::aws:policy/PowerUserAccess
   ```

1. To attach the policy, use the [attach-user-policy](https://docs.aws.amazon.com/cli/latest/reference/iam/attach-user-policy.html) command, and reference the environment variable that holds the policy ARN.

   ```
   $ aws iam attach-user-policy --user-name {{MyUser}} --policy-arn ${{POLICYARN}}
   ```

1. Verify that the policy is attached to the user by running the [list-attached-user-policies](https://docs.aws.amazon.com/cli/latest/reference/iam/list-attached-user-policies.html) command.

   ```
   $ aws iam list-attached-user-policies --user-name {{MyUser}}
   {
       "AttachedPolicies": [
           {
               "PolicyName": "PowerUserAccess",
               "PolicyArn": "arn:aws:iam::aws:policy/PowerUserAccess"
           }
       ]
   }
   ```

For more information, see [Access Management Resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/policies-additional-resources.html). This topic provides links to an overview of permissions and policies, and links to examples of policies for accessing Amazon S3, Amazon EC2, and other services.

## Setting an initial password for an IAM user

<a name="cli-services-iam-set-pw"></a>

The following command uses [create-login-profile](https://docs.aws.amazon.com/cli/latest/reference/iam/create-login-profile.html) to set an initial password on the specified user. When the user signs in for the first time, the user is required to change the password to something that only the user knows.

```
$ aws iam create-login-profile --user-name {{MyUser}} --password {{My!User1Login8P@ssword}} --password-reset-required
{
    "LoginProfile": {
        "UserName": "{{MyUser}}",
        "CreateDate": "2018-12-14T17:27:18Z",
        "PasswordResetRequired": true
    }
}
```

You can use the update-login-profile command to *change* the password for a user.

```
$ aws iam update-login-profile --user-name {{MyUser}} --password {{My!User1ADifferentP@ssword}}
```

## Creating an access key for an IAM user

<a name="cli-services-iam-create-creds"></a>

You can use the [create-access-key](https://docs.aws.amazon.com/cli/latest/reference/iam/create-access-key.html) command to create an access key for a user. An access key is a set of security credentials that consists of an access key ID and a secret key.

A user can create only two access keys at one time. If you try to create a third set, the command returns a LimitExceeded error.

```
$ aws iam create-access-key --user-name {{MyUser}}
{
    "AccessKey": {
        "UserName": "{{MyUser}}",
        "AccessKeyId": "AKIAIOSFODNN7EXAMPLE",
        "Status": "Active",
        "SecretAccessKey": "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY",
        "CreateDate": "2018-12-14T17:34:16Z"
    }
}
```

Use the [delete-access-key](https://docs.aws.amazon.com/cli/latest/reference/iam/delete-access-key.html) command to delete an access key for a user. Specify which access key to delete by using the access key ID.

```
$ aws iam delete-access-key --user-name {{MyUser}} --access-key-id AKIAIOSFODNN7EXAMPLE
```
