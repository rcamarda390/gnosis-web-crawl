---
title: "Tailscale CLI"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/tailscale-cli.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale CLI."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tailscale-cli-2.md
---

# Tailscale CLI

> Source: https://tailscale.com/docs/reference/tailscale-cli.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale CLI.

Last validated Jul 30, 2026

The Tailscale client includes a built-in command-line interface (CLI) you can use to manage and troubleshoot your device within your Tailscale network (known as a tailnet).

> Note: The Tailscale CLI is available for [all plans](https://tailscale.com/pricing).

## Using the Tailscale CLI

The location of the CLI varies depending on your platform:

#### Linux

On Linux, the CLI is your primary interface to Tailscale. The tailscale binary is likely already in your $PATH, so you can run commands with:

```shell
tailscale <command>
```

#### macOS

If you use the Standalone variant of the macOS client, you can install the CLI integration from the client settings. This feature requires macOS Ventura 13.0 or later.

1. From the Tailscale client, select Settings.
2. Locate CLI integration section, then select Show me how.
3. Select Install Now and provide the macOS administrator password.

This installs a tailscale CLI launcher to /usr/local/bin/tailscale, letting you type tailscale in the Terminal, without specifying the full path.

> Note:
>
> If you installed the macOS client through the App Store, the CLI is bundled inside the Tailscale app. Run commands with:
>
> ```shell
> /Applications/Tailscale.app/Contents/MacOS/Tailscale <command>
> ```
>
> If you frequently access the Tailscale CLI, you might find it convenient to add an alias to your .bashrc, .zshrc, or shell config to make it easier.
>
> ```shell
> alias tailscale="/Applications/Tailscale.app/Contents/MacOS/Tailscale"
> ```

> Note:
>
> Tailscale for macOS includes its CLI within the application executable. When you launch the Tailscale executable, it checks for specific environment variables (like SHLVL, TERM, TERM_PROGRAM, and PS1) to decide whether to launch as a macOS app with a windowed interface or as a CLI tool.
>
> If you're using the Tailscale CLI in a script (for instance, to parse the output of tailscale status), ensure you set the correct environment variables. If your script accidentally opens the macOS app version of Tailscale, you can force your script to run Tailscale as a CLI (instead of the macOS app) by setting the environment variable TAILSCALE_BE_CLI=1.

#### Windows

On Windows, you can access the CLI by executing the .exe from the Command Prompt.

## Using the Tailscale CLI (cont. 1)

```powershell
tailscale <command>
```

There is no CLI support for iOS and Android.

## Tab completion

The Tailscale CLI supports tab-completion for commands, flags, and arguments. You can configure tab-completion with the [completion command][ar-completion].

```shell
tailscale completion <shell> [--flags] [--descs]
```

Select your shell, then follow the instructions to load Tailscale CLI completions.

#### Bash

To load tab-completions for Bash, run the following command.

```shell
source <(tailscale completion bash)
```

Run the following command to load completions for every new session on Linux, then reload your shell.

```shell
tailscale completion bash > /etc/bash_completion.d/tailscale
```

Run the following command to load completions for every new session on macOS, then reload your shell.

```shell
tailscale completion bash > $(brew --prefix)/etc/bash_completion.d/tailscale
```

#### Zsh

> Note:
>
> You must have shell completion enabled for your Zsh environment.
>
> ```shell
> echo "autoload -U compinit; compinit" >> ~/.zshrc
> ```

Run the following command to load completions for Zsh, then reload your shell.

```shell
tailscale completion zsh > "${fpath[1]}/_tailscale"
```

#### Fish

Run the following command to load completions for Fish, then reload your shell.

```shell
tailscale completion fish > ~/.config/fish/completions/tailscale.fish
```

#### PowerShell

Run the following command to load completions for PowerShell.

```powershell
tailscale completion powershell | Out-String | Invoke-Expression
```

Run the following command, then source tailscale.ps1 from your PowerShell profile to load completions for every new session.

```powershell
tailscale completion powershell > tailscale.ps1
```

## Command Reference

Common flags for all commands:

* --socket=<path> Path to the tailscaled socket.
