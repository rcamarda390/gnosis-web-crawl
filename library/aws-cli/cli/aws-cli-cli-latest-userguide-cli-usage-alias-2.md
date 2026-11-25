---
title: "Creating and using aliases in the AWS CLI: Creating a sub-command alias"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-alias.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Creating and using aliases in the AWS CLI: Creating a sub-command alias."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-alias.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-alias-3.md
---

# Creating and using aliases in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-alias.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Creating and using aliases in the AWS CLI: Creating a sub-command alias.

## Creating a sub-command alias

<a name="cli-usage-alias-create-alias-sub-command"></a>

Note
The sub-command alias feature requires a minimum AWS CLI version of 1.11.24 or 2.0.0

You can create an alias for sub-commands by adding a command using the following syntax in the alias file you created in the previous step.

Syntax

```
[command {{commandGroup}}]
{{aliasname}} = {{command}} [{{--options}}]
```

The {{commandGroup}} is the command namespace, e.g. The command aws ec2 describe-regions is under the ec2 command group. The {{aliasname}} is what you call your alias. The {{command}} is the command you want to call, which can include other aliases. You can include options or parameters in your alias, or add them when calling your alias.

The following example creates an alias named aws ec2 regions using the [aws ec2 describe-regions](https://docs.aws.amazon.com/cli/latest/reference/ec2/describe-regions.html) command. Since this alias calls an existing AWS CLI command under the ec2 command namespace, you can write the command without the aws ec2 prefix.

```
[command ec2]
regions = describe-regions --query Regions[].RegionName
```

To create aliases from commands outside of the command namespace, prefix the full command with an exclamation mark. The following example creates an alias named aws ec2 instance-profiles using the [aws iam list-instance-profiles](https://docs.aws.amazon.com/cli/latest/reference/iam/list-instance-profiles.html) command.

```
[command ec2]
instance-profiles = !aws iam list-instance-profiles
```

Note
Aliases only use existing command namespaces and you cannot create new ones. e.g. You can't create an alias with the [command johnsmith] section as the johnsmith command namespace does not already exist.

## Creating a bash scripting alias

<a name="cli-usage-alias-create-alias-scripting"></a>

Warning
To use AWS CLI alias bash scripts, you must use a bash-compatible terminal

You can create an alias using bash scripts for more advanced processes using the following syntax.

Syntax

```
{{aliasname}} =
    !f() {
        {{script content}}
}; f
```

The {{aliasname}} is what you call your alias and {{script content}} is the script you want to run when you call the alias.

The following example uses opendns to output your current IP address. Since you can use aliases in other aliases, the following myip alias is useful to allow or revoke access for your IP address from within other aliases.

```
myip =
  !f() {
    dig +short myip.opendns.com @resolver1.opendns.com
  }; f
```

The following script example calls the previous aws myip alias to authorize your IP address for an Amazon EC2 security group ingress.

```
authorize-my-ip =
  !f() {
    ip=$(aws myip)
    aws ec2 authorize-security-group-ingress --group-id ${1} --cidr $ip/32 --protocol tcp --port 22
  }; f
```

When you call aliases that use bash scripting, the variables are always passed in the order that you entered them. In bash scripting, the variable names are not taken into consideration, only the order they appear. In the following textalert alias example, the variable for the --message option is first and --phone-number option is second.

```
textalert =
  !f() {
    aws sns publish --message "${1}" --phone-number ${2}
  }; f
```

## Step 3: Calling an alias

<a name="cli-usage-alias-call-alias"></a>

To run the alias you created in your alias file use the following syntax. You can add additional options when you call your alias.

Syntax

```
$ aws {{aliasname}}
```

The following example uses the aws whoami command alias.

```
$ aws whoami
{
    "UserId": "A12BCD34E5FGHI6JKLM",
    "Account": "1234567890987",
    "Arn": "arn:aws:iam::1234567890987:user/userName"
}
```

The following example uses the aws whoami alias with additional options to only return the Account number in text output.

```
$ aws whoami --query Account --output text
1234567890987
```

The following example uses the aws ec2 regions sub-command alias.

```
$ aws ec2 regions
[
    "ap-south-1",
    "eu-north-1",
    "eu-west-3",
    "eu-west-2",
...
```
