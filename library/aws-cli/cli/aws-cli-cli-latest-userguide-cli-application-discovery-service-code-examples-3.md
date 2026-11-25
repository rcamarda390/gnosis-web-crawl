---
title: "Application Discovery Service examples using AWS CLI: describe-configurations (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_application-discovery-service_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Application Discovery Service examples using AWS CLI: describe-configurations (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-application-discovery-service-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-application-discovery-service-code-examples-2.md
---

# Application Discovery Service examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_application-discovery-service_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Application Discovery Service examples using AWS CLI: describe-configurations (cont. 2).

## describe-configurations (cont. 2)

For more information, see [Using the Application Discovery Service API to query discovered configuration items](https://docs.aws.amazon.com/application-discovery/latest/userguide/discovery-api-queries.html) in the *AWS Application Discovery Service User Guide*.
Example 2: To describe selected application configurations
The following describe-configurations example describes the configurations of two specified applications. The action detects the type of asset from the configuration ID. Only one type of asset is allowed per command.

```
aws discovery describe-configurations \
    --configuration-ids {{"d-application-0ac39bc0e4fad0e42"}} {{"d-application-02444a45288013764q"}}
```
Output:

```
{
    "configurations": [
        {
            "application.serverCount": "0",
            "application.name": "Application-12345",
            "application.lastModifiedTime": "2016-12-13 23:53:27.0",
            "application.description": "",
            "application.timeOfCreation": "2016-12-13 23:53:27.0",
            "application.configurationId": "d-application-0ac39bc0e4fad0e42"
        },
        {
            "application.serverCount": "0",
            "application.name": "Application-67890",
            "application.lastModifiedTime": "2016-12-13 23:53:33.0",
            "application.description": "",
            "application.timeOfCreation": "2016-12-13 23:53:33.0",
            "application.configurationId": "d-application-02444a45288013764"
        }
    ]
}
```
For more information, see [Using the Application Discovery Service API to query discovered configuration items](https://docs.aws.amazon.com/application-discovery/latest/userguide/discovery-api-queries.html) in the *AWS Application Discovery Service User Guide*.
+  For API details, see [DescribeConfigurations](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/discovery/describe-configurations.html) in *AWS CLI Command Reference*.

## list-configurations

<a name="application-discovery-service_ListConfigurations_cli_topic"></a>

The following code example shows how to use list-configurations.

AWS CLI
To list all of the discovered servers meeting a set of filter conditions
The following list-configurations example lists discovered servers matching either of two hostname patterns and not running Ubuntu.

```
aws discovery list-configurations \
    --configuration-type {{SERVER}} \
    --filters name="server.hostName",values="172-31-35","172-31-42",condition="CONTAINS" name="server.osName",values="Ubuntu",condition="NOT_CONTAINS"
```
Output:

```
{
    "configurations": [
        {
            "server.osVersion": "3.14.48-33.39.amzn1.x86_64",
            "server.type": "EC2",
            "server.hostName": "ip-172-31-42-208",
            "server.timeOfCreation": "2016-10-28 23:44:30.0",
            "server.configurationId": "d-server-099385097ef9fbcfb",
            "server.osName": "Linux - Amazon Linux AMI release 2015.03",
            "server.agentId": "i-c142b99e"
        },
        {
            "server.osVersion": "3.14.48-33.39.amzn1.x86_64",
            "server.type": "EC2",
            "server.hostName": "ip-172-31-35-152",
            "server.timeOfCreation": "2016-10-28 23:44:00.0",
            "server.configurationId": "d-server-0c4f2dd1fee22c6c1",
            "server.osName": "Linux - Amazon Linux AMI release 2015.03",
            "server.agentId": "i-4447bc1b"
        }
    ]
}
```
For more information, see [Using the Application Discovery Service API to query discovered configuration items](https://docs.aws.amazon.com/application-discovery/latest/userguide/discovery-api-queries.html) in the *AWS Application Discovery Service User Guide*.
+  For API details, see [ListConfigurations](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/discovery/list-configurations.html) in *AWS CLI Command Reference*.
