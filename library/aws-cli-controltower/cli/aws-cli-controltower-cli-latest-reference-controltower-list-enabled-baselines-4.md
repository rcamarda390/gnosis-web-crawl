---
title: "list-enabled-baselines: Output"
category: cli
audience: agent
tags: ["aws-cli-controltower"]
source_url: https://docs.aws.amazon.com/cli/latest/reference/controltower/list-enabled-baselines.html
last_reviewed: 2026-11-25
verified_against: "aws-cli-controltower snapshot Needs verification 2026-11-25"
task: "Use list-enabled-baselines: Output."
relates_to:
  - by-subject/aws-cli-controltower/cli/aws-cli-controltower-cli-latest-reference-controltower-list-enabled-baselines.md
  - by-subject/aws-cli-controltower/cli/aws-cli-controltower-cli-latest-reference-controltower-list-enabled-baselines-3.md
---

# list-enabled-baselines

> Source: https://docs.aws.amazon.com/cli/latest/reference/controltower/list-enabled-baselines.html · Verified against: aws-cli-controltower snapshot Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use list-enabled-baselines: Output.

## Output

enabledBaselines -> (list)

Retuens a list of summaries of EnabledBaseline resources.

(structure)

Returns a summary of information about an EnabledBaseline object.

arn -> (string) [required]

The ARN of the EnabledBaseline resource

Constraints:
- min: 20
- max: 2048
- pattern: arn:aws[0-9a-zA-Z_\-:\/]+

baselineIdentifier -> (string) [required]

The specific baseline that is enabled as part of the EnabledBaseline resource.

baselineVersion -> (string)

The enabled version of the baseline.

driftStatusSummary -> (structure)

The drift status of the enabled baseline.

types -> (structure)

The types of drift that can be detected for an enabled baseline. Amazon Web Services Control Tower detects inheritance drift on enabled baselines that apply at the OU level.

inheritance -> (structure)

At least one account within the target OU does not match the baseline configuration defined on that OU. An account is in inheritance drift when it does not match the configuration of a parent OU, possibly a new parent OU, if the account is moved.

status -> (string)

The inheritance drift status for enabled baselines.

Possible values:
- IN_SYNC
- DRIFTED

source -> (structure)

Source drift occurs when an enabled baseline no longer matches the landing zone’s configuration.

status -> (string)

The source drift status for the enabled baseline.

Possible values:
- IN_SYNC
- DRIFTED

targetIdentifier -> (string) [required]

The target upon which the baseline is enabled.

parentIdentifier -> (string)

An ARN that represents an object returned by ListEnabledBaseline , to describe an enabled baseline.

Constraints:
- min: 20
- max: 2048
- pattern: arn:aws[0-9a-zA-Z_\-:\/]+

statusSummary -> (structure) [required]

The deployment summary of an EnabledControl or EnabledBaseline resource.

status -> (string)

The deployment status of the enabled resource.

## Output (cont. 1)

Valid values:
- SUCCEEDED : The EnabledControl or EnabledBaseline configuration was deployed successfully.
- UNDER_CHANGE : The EnabledControl or EnabledBaseline configuration is changing.
- FAILED : The EnabledControl or EnabledBaseline configuration failed to deploy.

Possible values:
- SUCCEEDED
- FAILED
- UNDER_CHANGE

lastOperationIdentifier -> (string)

The last operation identifier for the enabled resource.

Constraints:
- min: 36
- max: 36
- pattern: [a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}

nextToken -> (string)

A pagination token.

Constraints:
- pattern: .*\S+.*
