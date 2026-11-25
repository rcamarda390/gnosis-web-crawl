---
title: "get-landing-zone: Output"
category: cli
audience: agent
tags: ["aws-cli-controltower"]
source_url: https://docs.aws.amazon.com/cli/latest/reference/controltower/get-landing-zone.html
last_reviewed: 2026-11-25
verified_against: "aws-cli-controltower snapshot Needs verification 2026-11-25"
task: "Use get-landing-zone: Output."
relates_to:
  - by-subject/aws-cli-controltower/cli/aws-cli-controltower-cli-latest-reference-controltower-get-landing-zone.md
  - by-subject/aws-cli-controltower/cli/aws-cli-controltower-cli-latest-reference-controltower-get-landing-zone-2.md
---

# get-landing-zone

> Source: https://docs.aws.amazon.com/cli/latest/reference/controltower/get-landing-zone.html · Verified against: aws-cli-controltower snapshot Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use get-landing-zone: Output.

## Output

landingZone -> (structure)

Information about the landing zone.

version -> (string) [required]

The landing zone’s current deployed version.

Constraints:
- min: 3
- max: 10
- pattern: \d+.\d+

remediationTypes -> (list)

The types of remediation actions configured for the landing zone, such as automatic drift correction or compliance enforcement.

Constraints:
- min: 1
- max: 1

(string)

Possible values:
- INHERITANCE_DRIFT

arn -> (string)

The ARN of the landing zone.

Constraints:
- min: 20
- max: 2048
- pattern: arn:aws[0-9a-zA-Z_\-:\/]+

status -> (string)

The landing zone deployment status. One of ACTIVE , PROCESSING , FAILED .

Possible values:
- ACTIVE
- PROCESSING
- FAILED

latestAvailableVersion -> (string)

The latest available version of the landing zone.

Constraints:
- min: 3
- max: 10
- pattern: \d+.\d+

driftStatus -> (structure)

The drift status of the landing zone.

status -> (string)

The drift status of the landing zone.

Valid values:
- DRIFTED : The landing zone deployed in this configuration does not match the configuration that Amazon Web Services Control Tower expected.
- IN_SYNC : The landing zone deployed in this configuration matches the configuration that Amazon Web Services Control Tower expected.

Possible values:
- DRIFTED
- IN_SYNC

manifest -> (document) [required]

The landing zone manifest JSON text file that specifies the landing zone configurations.
