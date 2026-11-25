---
title: "CodeGuru Reviewer examples using AWS CLI: describe-code-review"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codeguru-reviewer_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CodeGuru Reviewer examples using AWS CLI: describe-code-review."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codeguru-reviewer-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codeguru-reviewer-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codeguru-reviewer-code-examples-4.md
---

# CodeGuru Reviewer examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codeguru-reviewer_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CodeGuru Reviewer examples using AWS CLI: describe-code-review.

## describe-code-review

<a name="codeguru-reviewer_DescribeCodeReview_cli_topic"></a>

The following code example shows how to use describe-code-review.

AWS CLI
To list details about a code review
The following describe-code-review example lists information about a review of code in the "mainline" branch of an AWS CodeCommit repository that is named "my-repo-name".

```
aws codeguru-reviewer describe-code-review \
    --code-review-arn {{arn:aws:codeguru-reviewer:us-west-2:123456789012:association:a1b2c3d4-5678-90ab-cdef-EXAMPLE22222:code-review:RepositoryAnalysis-my-repo-name}}
```
Output:

```
{
    "CodeReview": {
        "Name": "My-ecs-beta-repo-master-xs6di4kfd4j269dz",
        "CodeReviewArn": "arn:aws:codeguru-reviewer:us-west-2:123456789012:association:a1b2c3d4-5678-90ab-cdef-EXAMPLE22222:code-review:RepositoryAnalysis-my-repo-name",
        "RepositoryName": "My-ecs-beta-repo",
        "Owner": "123456789012",
        "ProviderType": "CodeCommit",
        "State": "Pending",
        "StateReason": "CodeGuru Reviewer is reviewing the source code.",
        "CreatedTimeStamp": 1618874226.226,
        "LastUpdatedTimeStamp": 1618874233.689,
        "Type": "RepositoryAnalysis",
        "SourceCodeType": {
            "RepositoryHead": {
                "BranchName": "mainline"
            }
        },
        "AssociationArn": "arn:aws:codeguru-reviewer:us-west-2:123456789012:association:a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
    }
}
```
For more information, see [View code review details](https://docs.aws.amazon.com/codeguru/latest/reviewer-ug/view-code-review-details.html) in the *Amazon CodeGuru Reviewer User Guide*.
+  For API details, see [DescribeCodeReview](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codeguru-reviewer/describe-code-review.html) in *AWS CLI Command Reference*.

## describe-recommendation-feedback

<a name="codeguru-reviewer_DescribeRecommendationFeedback_cli_topic"></a>

The following code example shows how to use describe-recommendation-feedback.

AWS CLI
To view information about feedback on a recommendation
The following describe-recommendation-feedback example displays information about feedback on a recommendation. This recommendation has one ThumbsUp reaction.

```
aws codeguru-reviewer describe-recommendation-feedback \
    --code-review-arn {{arn:aws:codeguru-reviewer:us-west-2:123456789012:association:a1b2c3d4-5678-90ab-cdef-EXAMPLE11111:code-review:RepositoryAnalysis-my-repository-name-branch-abcdefgh12345678}} \
    --recommendation-id {{3be1b2e5d7ef6e298a06499379ee290c9c596cf688fdcadb08285ddb0dd390eb}}
```
Output:

```
{
    "RecommendationFeedback": {
        "CodeReviewArn": "arn:aws:codeguru-reviewer:us-west-2:123456789012:association:a1b2c3d4-5678-90ab-cdef-EXAMPLE11111:code-review:RepositoryAnalysis-my-repository-name-branch-abcdefgh12345678",
        "RecommendationId": "3be1b2e5d7ef6e298a06499379ee290c9c596cf688fdcadb08285ddb0dd390eb",
        "Reactions": [
            "ThumbsUp"
        ],
        "UserId": "aws-user-id",
        "CreatedTimeStamp": 1618877070.313,
        "LastUpdatedTimeStamp": 1618877948.881
    }
}
```
For more information, see [View recommendations and provide feedback](https://docs.aws.amazon.com/codeguru/latest/reviewer-ug/give-feedback-from-code-review-details.html) and [Step 4: Provide feedback](https://docs.aws.amazon.com/codeguru/latest/reviewer-ug/provide-feedback.html) in the *Amazon CodeGuru Reviewer User Guide*.
+  For API details, see [DescribeRecommendationFeedback](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codeguru-reviewer/describe-recommendation-feedback.html) in *AWS CLI Command Reference*.
