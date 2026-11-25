---
title: "Login for AWS local development using console credentials: Log in to the AWS CLI with the aws login command."
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sign-in.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Login for AWS local development using console credentials: Log in to the AWS CLI with the aws login command.."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-sign-in.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-sign-in-3.md
---

# Login for AWS local development using console credentials

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sign-in.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Login for AWS local development using console credentials: Log in to the AWS CLI with the aws login command..

## Log in to the AWS CLI with the aws login command.

<a name="cli-configure-sign-in-login-command"></a>

Run the aws login command to authenticate using your existing AWS Management Console credentials. If you have not previously configured a profile, you're prompted for additional information. To sign in or configure a profile follow the below steps.

1. In your preferred terminal, run the aws login command.

   ```
   $ aws login
   ```

   To sign in to a named profile or create a new one, use the --profile option.

   ```
   $ aws login --profile my-dev-profile
   ```
   + If this is a new profile or no AWS Region has been specified, the AWS CLI prompts you to provide a region.

     ```
     No AWS region has been configured. The AWS region is the geographic location of
     your AWS resources.

     If you've used AWS before and already have resources in your account, tell us
     which region they were created in. If you haven't created resources in your account
     before, you can pick the region closest to you:
     https://docs.aws.amazon.com/global-infrastructure/latest/regions/aws-regions.html.
     You are able to change the region in the CLI at any time with the command
     `aws configure set region NEW_REGION`.

     AWS Region [us-east-1]:
     ```
   + If the device using the AWS CLI does not have a browser, you can use the --remote option to provide a url for you to open on a browser-enabled device.

     ```
     $ aws login --remote
     ```
Note
You can control access to same-device (aws login) and cross-device (aws login --remote) authentication. Use the following resource ARNs in any relevant IAM policy.
arn:aws:signin:{{region}}:{{account-id}}:oauth2/public-client/localhost — Use this ARN for same-device authentication with aws login.
arn:aws:signin:{{region}}:{{account-id}}:oauth2/public-client/remote — Use this ARN for cross-device authentication with aws login --remote.

1. The AWS CLI attempts to open your default browser for the sign in process of your AWS account.

## Log in to the AWS CLI with the aws login command. (cont. 1)

   ```
   Attempting to open the login page for `us-east-1` in your default browser.
   If the browser does not open, use the following URL to complete your login:
   https://signin.us-east-1.amazonaws.com/authorize?<abbreviated>

   If you cannot connect to this URL, make sure that you have specified a valid region.
   ```
   + If you used the --remote option, instructions to manually start the sign in process are displayed based on the type of authorization you are using. The URL displayed is a unique URL starting with: https://us-east-1.signin.amazonaws.com/authorize. Once you complete the browser log in, you will need to copy and paste the resulting authorization code back in the CLI.

     ```
     Browser will not be automatically opened.
     Please visit the following URL:
     https://{{region}}.signin.amazonaws.com/authorize?<abbreviated>

     Please enter the authorization code displayed in the browser:
     ```

1. In the browser, select your credentials to use from the displayed list and then return to your terminal.
   + If the profile you are configuring has a previously configured login session that does not match your new session, the AWS CLI prompts you to confirm that you are switching the session that corresponds to the existing profile.

     ```
     Profile signin is already configured to use session arn:aws:iam::{{0123456789012}}:{{user/ReadOnly}}.
     Do you want to overwrite it to use arn:aws:iam::{{0123456789012}}:{{user/Admin}} instead? (y/n):.
     ```

1. A final message describes the completed profile configuration. You can now use this profile to request credentials. Use the aws login command to request and retrieve the credentials needed to run commands.

   The authentication token is cached to disk under the .aws/login/cache directory with a filename based on the resolved profile.
