---
title: "Device Farm examples using AWS CLI: list-projects"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_device-farm_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Device Farm examples using AWS CLI: list-projects."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-device-farm-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-device-farm-code-examples-2.md
---

# Device Farm examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_device-farm_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Device Farm examples using AWS CLI: list-projects.

## list-projects

<a name="device-farm_ListProjects_cli_topic"></a>

The following code example shows how to use list-projects.

AWS CLI
To list projects
The following list-projects example retrieves a list of projects.

```
aws devicefarm list-projects
```
Output:

```
{
    "projects": [
        {
            "name": "myproject",
            "arn": "arn:aws:devicefarm:us-west-2:123456789012:project:a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "created": 1503612890.057
        },
        {
            "name": "otherproject",
            "arn": "arn:aws:devicefarm:us-west-2:123456789012:project:a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "created": 1505257519.337
        }
    ]
}
```
For more information, see [Projects in AWS Device Farm](https://docs.aws.amazon.com/devicefarm/latest/developerguide/projects.html) in the *AWS Device Farm Developer Guide*.
+  For API details, see [ListProjects](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/devicefarm/list-projects.html) in *AWS CLI Command Reference*.
