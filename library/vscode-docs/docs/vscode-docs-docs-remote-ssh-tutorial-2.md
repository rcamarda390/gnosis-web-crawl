---
title: "Remote development over SSH: Add SSH key to your VM"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/remote/ssh-tutorial.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Remote development over SSH: Add SSH key to your VM."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-ssh-tutorial.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-ssh-tutorial-3.md
---

# Remote development over SSH

> Source: https://code.visualstudio.com/docs/remote/ssh-tutorial.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Remote development over SSH: Add SSH key to your VM.

## Add SSH key to your VM

In the previous step, you generated an SSH key pair. Select Use existing public key in the dropdown for SSH public key source so that you can use the public key you just generated. Take the public key and paste it into your VM setup, by copying the entire contents of the id_ed25519.pub in the SSH public key. You also want to allow your VM to accept inbound SSH traffic by selecting Allow selected ports and choosing SSH (22) from the Select inbound ports dropdown list.

Add SSH public key to VM

### Auto shutdown

A cool feature of using Azure VMs is the ability to enable auto shutdown (because let's face it, we all forget to turn off our VMs…). If you go to the Management tab, you can set the time you want to shut down the VM daily.

Virtual machine auto-shutdown

Select Review and Create, then Create, and Azure will deploy your VM for you!

Once the deployment is finished (it may take several minutes), go to the new resource view for your virtual machine.

## Connect using SSH

Now that you've created an SSH host, let's connect to it!

You'll have noticed an indicator on the bottom-left corner of the Status bar. This indicator tells you in which context VS Code is running (local or remote). Click on the indicator to bring up a list of Remote extension commands.

Remote extension commands

Choose the Connect to Host... command in the Remote-SSH section and connect to the host by entering connection information for your VM in the following format: user@hostname.

The user is the username you set when adding the SSH public key to your VM. For the hostname, go back to the [Azure portal](https://portal.azure.com) and in the Overview pane of the VM you created, copy the Public IP address.

Virtual machine public IP address

Before connecting in Remote - SSH, you can verify you're able to connect to your VM via a command prompt using ssh user@hostname.

> Note: If you run into an error ssh: connect to host <host ip> port 22: Connection timed out, you may need to delete NRMS-Rule-106 from the Networking tab of your VM:

Virtual machine list of NRMS rules

Set the user and hostname in the connection information text box.

Set user and host name

VS Code will now open a new window (instance). You'll then see a notification that the "VS Code Server" is initializing on the SSH Host. Once the VS Code Server is installed on the remote host, it can run extensions and talk to your local instance of VS Code.

Initializing VS Code Server

You'll know you're connected to your VM by looking at the indicator in the Status bar. It shows the hostname of your VM.

SSH indicator in Status bar

The Remote - SSH extension also contributes a new icon on your Activity bar, and clicking on it will open the Remote explorer. From the dropdown, select SSH Targets, where you can configure your SSH connections. For instance, you can save the hosts you connect to the most and access them from here instead of entering the user and hostname.

Remote button on Activity bar

## Connect using SSH (cont. 1)

Once you're connected to your SSH host, you can interact with files and open folders on the remote machine. If you open the integrated terminal (kb(workbench.action.terminal.toggleTerminal)), you'll see you're working inside a bash shell while you're on Windows.

Checking uname in the terminal

You can use the bash shell to browse the file system on the VM. You can also browse and open folders on the remote home directory with File > Open Folder.

Remote open folder

## Create your Node.js application

In this step, you will create a simple Node.js application. You will use an application generator to quickly scaffold out the application from a terminal.

## Install Node.js and npm

From the integrated terminal (kb(workbench.action.terminal.toggleTerminal)), update the packages in your Linux VM, then install Node.js, which includes npm, the Node.js package manager.

```bash
sudo apt-get update
curl -sL https://deb.nodesource.com/setup_lts.x | sudo -E bash -
sudo apt-get install -y nodejs
```

You can verify the installations by running:

```bash
node --version
npm --version
```
