---
title: "AWS IoT SiteWise examples using AWS CLI: update-project"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iotsitewise_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT SiteWise examples using AWS CLI: update-project."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotsitewise-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotsitewise-code-examples-19.md
---

# AWS IoT SiteWise examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iotsitewise_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT SiteWise examples using AWS CLI: update-project.

## update-project

<a name="iotsitewise_UpdateProject_cli_topic"></a>

The following code example shows how to use update-project.

AWS CLI
To update a project's details
The following update-project example updates a wind farm project.

```
aws iotsitewise update-project \
    --project-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --project-name {{"Wind Farm 1"}} \
    --project-description {{"Contains asset visualizations for Wind Farm #1 for Example Corp."}}
```
This command produces no output.
For more information, see [Changing project details](https://docs.aws.amazon.com/iot-sitewise/latest/appguide/edit-project-details.html) in the *AWS IoT SiteWise Monitor Application Guide*.
+  For API details, see [UpdateProject](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotsitewise/update-project.html) in *AWS CLI Command Reference*.
