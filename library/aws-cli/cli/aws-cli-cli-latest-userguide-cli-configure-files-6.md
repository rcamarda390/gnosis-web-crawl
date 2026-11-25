---
title: "Configuration and credential file settings in the AWS CLI: Set and view configuration settings using commands"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-files.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Configuration and credential file settings in the AWS CLI: Set and view configuration settings using commands."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files-5.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files-7.md
---

# Configuration and credential file settings in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-files.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configuration and credential file settings in the AWS CLI: Set and view configuration settings using commands.

## Set and view configuration settings using commands

<a name="cli-configure-files-methods"></a>

There are several ways to view and set your configuration settings using commands.

[aws configure](https://docs.aws.amazon.com/cli/v1/reference/configure/index.html)
Run this command to quickly set and view your credentials, Region, and output format. The following example shows sample values.

```
$ aws configure
AWS Access Key ID [None]: {{AKIAIOSFODNN7EXAMPLE}}
AWS Secret Access Key [None]: {{wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY}}
Default region name [None]: {{us-west-2}}
Default output format [None]: {{json}}
```

[aws configure set](https://docs.aws.amazon.com/cli/v1/reference/configure/set.html)
You can set any credentials or configuration settings using aws configure set. Specify the profile that you want to view or modify with the --profile setting.
For example, the following command sets the region in the profile named integ.

```
$ aws configure set region {{us-west-2}} --profile {{integ}}
```
To remove a setting, manually delete the setting in your config and credentials files in a text editor.

[aws configure get](https://docs.aws.amazon.com/cli/v1/reference/configure/get.html)
You can retrieve any credentials or configuration settings you've set using aws configure get. Specify the profile that you want to view or modify with the --profile setting.
For example, the following command retrieves the region setting in the profile named integ.

```
$ aws configure get {{region}} --profile {{integ}}
us-west-2
```
If the output is empty, the setting is not explicitly set and uses the default value.

## Set and view configuration settings using commands (cont. 1)

[aws configure import](https://docs.aws.amazon.com/cli/latest/reference/reference/configure/import.html)
Import CSV credentials generated from the IAM web console. This is not for credentials generated from IAM Identity Center; customers who use IAM Identity Center should use aws configure sso. A CSV file is imported with the profile name matching the username. The CSV file must contain the following headers.
+ User Name
+ Access key ID
+ Secret access key
During initial key pair creation, once you close the Download .csv file dialog box, you cannot access your secret access key after you close the dialog box. If you need a .csv file, you'll need to create one yourself with the required headers and your stored key pair information. If you do not have access to your key pair information, you need to create a new key pair.

```
$ aws configure import --csv {{file://credentials.csv}}
```

[aws configure list](https://docs.aws.amazon.com/cli/v1/reference/configure/list.html)
To list configuration data, use the aws configure list command. This command lists the profile, access key, secret key, and region configuration information used for the specified profile. For each configuration item, it shows the value, where the configuration value was retrieved, and the configuration variable name.
For example, if you provide the AWS Region in an environment variable, this command shows you the name of the region you've configured, that this value came from an environment variable, and the name of the environment variable.
For temporary credential methods such as roles and IAM Identity Center, this command displays the temporarily cached access key and secret access key is displayed.
