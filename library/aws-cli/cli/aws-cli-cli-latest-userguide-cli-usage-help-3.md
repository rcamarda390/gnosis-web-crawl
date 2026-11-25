---
title: "Accessing help and resources for the AWS CLI: The built-in AWS CLI help command (cont. 4)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-help.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Accessing help and resources for the AWS CLI: The built-in AWS CLI help command (cont. 4)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-help.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-help-2.md
---

# Accessing help and resources for the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-help.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Accessing help and resources for the AWS CLI: The built-in AWS CLI help command (cont. 4).

## The built-in AWS CLI help command (cont. 4)

```
{
    "Reservations": [
        {
            "OwnerId": "012345678901",
            "ReservationId": "r-4c58f8a0",
            "Groups": [],
            "RequesterId": "012345678901",
            "Instances": [
                {
                    "Monitoring": {
                        "State": "disabled"
                    },
                    "PublicDnsName": "ec2-52-74-16-12.us-west-2.compute.amazonaws.com",
                    "State": {
                        "Code": 16,
                        "Name": "running"
                    },
...
```
Each reservation object contains fields describing the reservation and an array of instance objects, each with its own fields (for example, PublicDnsName) and objects (for example, State) that describe it.
Windows users
You can *pipe* (\|) the output of the help command to the more command to view the help file one page at a time. Press the space bar or PgDn to view more of the document, and q to quit.

```
C:\> aws ec2 describe-instances help | more
```

## AWS CLI reference guide

<a name="cli-reference"></a>

The help files contain links that cannot be viewed or navigated to from the command line. You can view and interact with these links by using the online [AWS CLI version 2 reference guide](https://docs.aws.amazon.com/cli/latest/reference/index.html). The reference also contains the help content for all AWS CLI commands. The descriptions are presented for easy navigation and viewing on mobile, tablet, or desktop screens.

## API documentation

<a name="api-reference"></a>

All commands in the AWS CLI correspond to requests made to an AWS service's public API. Each service with a public API has an API reference that can be found on the service's home page on the [AWS Documentation website](https://docs.aws.amazon.com/). The content for an API reference varies based on how the API is constructed and which protocol is used. Typically, an API reference contains detailed information about the operations supported by the API, the data sent to and from the service, and any error conditions that the service can report.

API Documentation Sections
+  Actions – Detailed information on each operation and its parameters (including constraints on length or content, and default values). It lists the errors that can occur for this operation. Each operation corresponds to a subcommand in the AWS CLI.
+  Data Types – Detailed information about structures that a command might require as a parameter, or return in response to a request.
+  Common Parameters – Detailed information about the parameters that are shared by all of action for the service.
+  Common Errors – Detailed information about errors that can be returned by any of the service's operations.

The name and availability of each section can vary, depending on the service.

Service-specific CLIs
Some services have a separate CLI that dates from before a single AWS CLI was created to work with all services. These service-specific CLIs have separate documentation that is linked from the service's documentation page. Documentation for service-specific CLIs do not apply to the AWS CLI.

## Troubleshooting errors

<a name="help-tshoot"></a>

For help diagnosing and fixing AWS CLI errors, see [Troubleshooting errors for the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chap-troubleshooting.md).

## Additional help

<a name="help-additional"></a>

For additional help with your AWS CLI issues, visit the [AWS CLI community](https://github.com/aws/aws-cli/issues) on *GitHub*.
