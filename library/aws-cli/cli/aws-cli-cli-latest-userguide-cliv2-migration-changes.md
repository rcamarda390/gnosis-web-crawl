---
title: "New features and changes in the AWS CLI version 2"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cliv2-migration-changes.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use New features and changes in the AWS CLI version 2."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes-2.md
---

# New features and changes in the AWS CLI version 2

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cliv2-migration-changes.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use New features and changes in the AWS CLI version 2.

This topic describes new features and changes in behavior between AWS CLI version 1 and AWS CLI version 2. These changes might require you to update your scripts or commands to get the same behavior in version 2 as you did in version 1.

Topics
+ AWS CLI version 2 new features
+ Breaking changes between AWS CLI version 1 and AWS CLI version 2

## AWS CLI version 2 new features

<a name="cliv2-migration-changes-features"></a>

The AWS CLI version 2 is the most recent major version of the AWS CLI and supports all of the latest features. Some features introduced in version 2 are not backported to version 1 and you must upgrade to access those features. These features include the following:

Python interpreter not needed
The AWS CLI version 2 doesn't need a separate install of Python. It includes an embedded version.

[Wizards](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-wizard.md)
You can use a wizard with the AWS CLI version 2. The wizard guides you through constructing certain commands.

[IAM Identity Center authentication](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-sso.md)
If your organization uses AWS IAM Identity Center (IAM Identity Center), your users can sign in to Active Directory, a built-in IAM Identity Center directory, or [another IdP connected to IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-identity-source-idp.html). Then, they are mapped to an AWS Identity and Access Management (IAM) role that allows you to run AWS CLI commands.

[Auto-prompt](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-parameters-prompting.md)
When enabled, the AWS CLI version 2 can prompt you for commands, parameters, and resources when you run an aws command.

[Running the official Amazon ECR Public or Docker images for the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-docker.md)
The official Docker image for the AWS CLI provides isolation, portability, and security that AWS directly supports and maintains. This way, you can use the AWS CLI version 2 in a container-based environment without having to manage the installation yourself.

[Client-side pager](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-pagination.md)
The AWS CLI version 2 provides the use of a client-side pager program for output. By default, this feature is turned on and returns all output through your operating system’s default pager program.
