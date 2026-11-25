---
title: "MediaLive examples using AWS CLI: create-channel (cont. 4)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_medialive_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use MediaLive examples using AWS CLI: create-channel (cont. 4)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-medialive-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-medialive-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-medialive-code-examples-4.md
---

# MediaLive examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_medialive_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MediaLive examples using AWS CLI: create-channel (cont. 4).

## create-channel (cont. 4)

The output repeats back the contents of the JSON file, plus the following values. All parameters are ordered alphabetically.
ARN for the channel. The last part of the ARN is the unique channel ID.EgressEndpoints is blank in this example channel because it used only for PUSH inputs. When it applies it shows the addresses on MediaLive that content is pushed to.OutputGroups, Outputs. These show all the parameters for the output group and outputs, including those that you didn't include but that are relevant to this channel. The parameters might be empty (perhaps indicating the parameter or feature is disabled in this channel configuration) or might show the default value that will apply.LogLevel is set to the default (DISABLED).Tags is empty (the default for this parameter).PipelinesRunningCount and State show the current status of the channel.
Output:
