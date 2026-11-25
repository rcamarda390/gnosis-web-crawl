---
title: "Installing or updating to the latest version of the AWS CLI: Windows (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Installing or updating to the latest version of the AWS CLI: Windows (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-install.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-install-13.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-install-15.md
---

# Installing or updating to the latest version of the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Installing or updating to the latest version of the AWS CLI: Windows (cont. 1).

## Windows (cont. 1)

1. Download the script to a file.

   ```
   C:\> irm 'https://awscli.amazonaws.com/v2/install.ps1' -OutFile install.ps1
   ```

1. Confirm that the Authenticode signature is valid. The Status must be Valid, which indicates that the script is unaltered and chains to a trusted certificate authority.

   ```
   C:\> Get-AuthenticodeSignature .\install.ps1

       Directory: C:\Users\{{username}}

   SignerCertificate                         Status      Path
   -----------------                         ------      ----
   {{THUMBPRINT}}     Valid       install.ps1
   ```

1. Confirm that the script is signed by Amazon. Inspect the signer certificate and verify that the subject organization (O) is an Amazon signing organization – for example, Amazon.com Services LLC, Amazon Web Services, Inc., or Amazon.com, Inc. – and that the issuer is a DigiCert certificate authority.

   ```
   C:\> (Get-AuthenticodeSignature .\install.ps1).SignerCertificate | Format-List Subject, Issuer

   Subject : CN="Amazon Web Services, Inc.", OU=AWS, O="Amazon Web Services, Inc.", L=Seattle, S=Washington, C=US
   Issuer  : CN=DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1, O="DigiCert, Inc.", C=US
   ```

1. After the signature is verified, run the local copy of the script, and then delete it. To install for all users instead, run this from an elevated (Administrator) PowerShell prompt and add the -System argument.

   ```
   C:\> try { .\install.ps1 } finally { Remove-Item install.ps1 }
   ```

To update the AWS CLI, see AWS CLI update instructions.

#### [ MSI installer - All users ]

Use the AWSCLIV2.msi installer to install the AWS CLI for all users on the machine. This installation type requires admin rights.

1. Download and run the AWS CLI MSI installer for Windows (64-bit):

   [https://awscli.amazonaws.com/AWSCLIV2.msi](https://awscli.amazonaws.com/AWSCLIV2.msi)

   Alternatively, you can run the msiexec command to run the MSI installer.

## Windows (cont. 2)

   ```
   C:\> msiexec.exe /i https://awscli.amazonaws.com/AWSCLIV2.msi
   ```

   For various parameters that can be used with msiexec, see [msiexec](https://docs.microsoft.com/en-us/windows-server/administration/windows-commands/msiexec) on the *Microsoft Docs* website. For example, you can use the /qn flag for a silent installation.

   ```
   C:\> msiexec.exe /i https://awscli.amazonaws.com/AWSCLIV2.msi {{/qn}}
   ```

1. To confirm the installation, open the Start menu, search for cmd to open a command prompt window, and at the command prompt use the aws --version command.

   ```
   C:\> aws --version
   aws-cli/2.27.41 Python/3.11.6 Windows/10 exe/AMD64 prompt/off
   ```

   If Windows is unable to find the program, you might need to close and reopen the command prompt window to refresh the path, or follow the troubleshooting in [Troubleshooting errors for the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chap-troubleshooting.md).

#### [ MSI installer - Current user ]

Use the AWSCLIV2-User.msi installer to install the AWS CLI for only the current user. This installation type does not require admin rights. The install commands and AWS CLI functionality are the same as the all-users installation.

1. Download and run the AWS CLI MSI installer for Windows (64-bit):

   [https://awscli.amazonaws.com/AWSCLIV2-User.msi](https://awscli.amazonaws.com/AWSCLIV2-User.msi)

   Alternatively, you can run the msiexec command to run the MSI installer.

   ```
   C:\> msiexec.exe /i https://awscli.amazonaws.com/AWSCLIV2-User.msi
   ```

   For various parameters that can be used with msiexec, see [msiexec](https://docs.microsoft.com/en-us/windows-server/administration/windows-commands/msiexec) on the *Microsoft Docs* website. For example, you can use the /qn flag for a silent installation.

   ```
   C:\> msiexec.exe /i https://awscli.amazonaws.com/AWSCLIV2-User.msi {{/qn}}
   ```
