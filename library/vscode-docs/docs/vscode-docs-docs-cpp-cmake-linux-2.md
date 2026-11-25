---
title: "Get started with CMake Tools on Linux: Configure Hello World"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/cpp/cmake-linux.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Get started with CMake Tools on Linux: Configure Hello World."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-cpp-cmake-linux.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-cpp-cmake-linux-3.md
---

# Get started with CMake Tools on Linux

> Source: https://code.visualstudio.com/docs/cpp/cmake-linux.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Get started with CMake Tools on Linux: Configure Hello World.

## Configure Hello World

Before you can use the CMake Tools extension to build a project, you need to configure it to know about the compilers on your system. There are two ways to configure CMake in VS Code:

- Use CMake Presets (recommended)
- Use CMake Kits/Variants

#### Configure using CMake Presets
We recommend using CMake Presets for managing your CMake configurations. CMake Presets enable you to specify a common JSON file, where you store all the configurations for your project. You can then share this file with others, across different IDEs, and across different operating systems.

If you created a project by following the step in [Create a CMake project](by-subject/vscode-docs/docs/vscode-docs-docs-cpp-cmake-quickstart.md), your project is configured to use CMake Presets.

If your project has a CMakePresets.json file, you can use the Configure and Build presets for specifying how to build your project on your machine.

You can view the active configuration of presets in the Project Status in the CMake Tools view under the Configure and Build node. You can select these nodes at any time to set or change your Configure and Build presets.

CMake Side Panel with presets

You can also set any of your presets by running the CMake: Select Configure Preset or CMake: Select Build Preset commands in the Command Palette (kb(workbench.action.showCommands)).

CMake Select presets

#### Configure using CMake Kits
If your project does not have a CMakePresets.json file, you need to use kits. A kit represents a toolchain, which is the compiler, linker, and other tools used to build your project.

To scan for kits:

1. Open the Command Palette (kb(workbench.action.showCommands)) and run CMake: Select a Kit. The extension automatically scans for kits on your computer and creates a list of compilers found on your system.

1. Select the compiler you want to use. For example, depending on the compilers you have installed, you might see something like:

Select the kit

## Configure Hello World (cont. 1)

    The kit you selected previously is now shown in the Project Status section in the CMake Tools view.

Selected kit in Sidebar

To change the kit, you can select the kit in the Project Status section in the CMake Tools view, or run the CMake: Select a Kit command again from the Command Palette. If you don't see the compiler you're looking for, you can edit the cmake-tools-kits.json file in your project. To edit the file, open the Command Palette (kb(workbench.action.showCommands)) and run the CMake: Edit User-Local CMake Kits command.

Then, you'll need to select a variant.

A variant contains instructions for how to build your project. By default, the CMake Tools extension provides four variants, each corresponding to a default build type: Debug, Release, MinRelSize, and RelWithDebInfo. These options do the following:

Debug: disables optimizations and includes debug info.
Release : Includes optimizations but no debug info.
MinRelSize : Optimizes for size. No debug info.
RelWithDebInfo : Optimizes for speed and includes debug info.

To select a variant, open the Command Palette (kb(workbench.action.showCommands)) run the CMake: Select Variant command.

Select variant

Select Debug to include debug information with your build.

Select debug variant type

The selected variant will appear in the Status bar next to the active kit.

## CMake: Configure

Now that you've selected your configuration settings via presets or kits/variants, open the Command Palette (kb(workbench.action.showCommands)) and run the CMake: Configure command to configure your project. This generates build files in the project's build folder using the configurations you selected.

## Build hello world

After configuring your project, you're ready to build. Open the Command Palette (kb(workbench.action.showCommands)) and run the CMake: Build command, or select the Build button from the status bar.

Build

You can select which targets you'd like to build by selecting CMake: Set Build Target from the Command Palette. By default, CMake Tools builds all targets. The selected target will appear in the Project Status view in  the CMake Tools sidebar underneath the Build node and can be set from there as well.

Build Target
