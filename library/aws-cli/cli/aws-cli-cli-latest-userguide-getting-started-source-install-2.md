---
title: "Building and installing the AWS CLI from source: Quicksteps"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-source-install.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Building and installing the AWS CLI from source: Quicksteps."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-source-install.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-source-install-3.md
---

# Building and installing the AWS CLI from source

> Source: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-source-install.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Building and installing the AWS CLI from source: Quicksteps.

## Quicksteps

<a name="source-getting-started-install-quicksteps"></a>

Note
All code examples are assumed to run from the root of the source directory.

To build and install the AWS CLI from source, follow the steps in this section. The AWS CLI leverages [GNU Autotools](https://www.gnu.org/software/automake/faq/autotools-faq.html) to install from source. In the simplest case, the AWS CLI can be installed from source by running the default example commands from the root of the AWS CLI GitHub repository.

1. Setup all requirements for your environment. This includes being able to run [GNU Autotools](https://www.gnu.org/software/automake/faq/autotools-faq.html) generated files and Python 3.8 or later is installed.

1. In your terminal, navigate to the top level of the AWS CLI source folder and run the ./configure command. This command checks the system for all required dependencies and generates a Makefile for building and installing the AWS CLI based on detected and specified configurations.

#### [ Linux and macOS ]

   The following ./configure command example sets the build configuration for the AWS CLI using default settings.

   ```
   $ ./configure
   ```

#### [ Windows PowerShell ]

   Before running any commands calling MSYS2, you must preserve your current working directory:

   ```
   PS C:\> $env:CHERE_INVOKING = 'yes'
   ```

   Then use the following ./configure command example to set the build configuration for the AWS CLI using your local path to your Python executable, installing to C:\\Program Files\\AWSCLI, and downloading all dependencies.

   ```
   PS C:\> {{C:\msys64\usr\bin\bash}}  -lc " PYTHON='{{C:\path\to}}\python.exe' ./configure --prefix='C:\Program Files\AWSCLI' --with-download-deps "
   ```

   For details, available configuration options, and default setting information, see the Step 2: Configuring the AWS CLI source installation section.

## Quicksteps (cont. 1)

1. Run the make command. This command builds the AWS CLI according to your configuration settings.

   The following make command example builds with default options using your existing ./configure settings.

#### [ Linux and macOS ]

   ```
   $ make
   ```

#### [ Windows PowerShell ]

   ```
   PS C:\> C:\msys64\usr\bin\bash -lc "make"
   ```

   For details and available build options, see the Step 3: Building the AWS CLI section.

1. Run the make install command. This command installs your built AWS CLI to the configured location on your system.

   The following make install command example installs your built AWS CLI and creates symlinks in your configured locations using default command settings.

#### [ Linux and macOS ]

   ```
   $ make install
   ```

#### [ Windows PowerShell ]

   ```
   PS C:\> C:\msys64\usr\bin\bash -lc "make install"
   ```

   After installing, add the path to the AWS CLI using the following:

   ```
   PS C:\> $Env:PATH +=";C:\Program Files\AWSCLI\bin\"
   ```

   For details and available install options, see the Step 4: Installing the AWS CLI section.

1. Confirm the AWS CLI successfully installed using the following command:

   ```
   $ aws --version
   aws-cli/2.27.41 Python/3.11.6 Windows/10 exe/AMD64 prompt/off
   ```

   For troubleshooting steps for install errors see the Troubleshooting AWS CLI install and uninstall errors section.
