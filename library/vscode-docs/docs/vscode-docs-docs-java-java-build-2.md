---
title: "Java build tools in VS Code: Execute Maven commands and goals"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/java/java-build.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Java build tools in VS Code: Execute Maven commands and goals."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-java-java-build.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-java-java-build-3.md
---

# Java build tools in VS Code

> Source: https://code.visualstudio.com/docs/java/java-build.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Java build tools in VS Code: Execute Maven commands and goals.

## Execute Maven commands and goals

By right-clicking each Maven project in the Explorer, you can conveniently run Maven goals.

<video src="images/java-build/maven-run.mp4" autoplay loop muted playsinline controls title="Run Maven goals">
</video>

The extension also preserves the history of goals for each project, so you can quickly rerun the previous command, which is useful when you're running a long custom goal.

There are two ways to rerun a goal:

1. In the Command Palette, run Maven: History, then select a project and a command from its history.
2. Right-click a project and select History. You can then select a previous command from history.

<video src="images/java-build/maven-history.mp4" autoplay loop muted playsinline controls title="Run goals from Maven history">
</video>

You can also specify your favorite commands in settings for future execution.

<video src="images/java-build/maven-favorite-command.mp4" autoplay loop muted playsinline controls title="Specify favorite commands">
</video>

For each plug-in you use with your project, the extension also provides you an easy way to access the goals within each plugin.

<video src="images/java-build/maven-plugin-goal.mp4" autoplay loop muted playsinline controls title="Easy way to access goals within each plugin">
</video>

To debug Maven goals, right-click on a goal and start debugging. The Maven extension will call the Java debugger with the right parameters. This is a handy, time-saving feature.

<video src="images/java-build/debug-maven-plugin-goals.mp4" autoplay loop muted playsinline controls title="Debug Maven goals">
</video>

## Generate project from Maven Archetype

Another handy feature provided by this extension is to generate a Maven project from [Archetype](https://maven.apache.org/guides/introduction/introduction-to-archetypes.html). The extension loads archetypes listed in local/remote catalogs. After selection, the extension sends mvn archetype:generate -D... to the terminal.

There are several ways to create a Maven project:

1. From the Maven Explorer, select the + Create Maven Project button.

Create Maven Project

2. Open the Command Palette (kb(workbench.action.showCommands)), search for Create Java Project command.

   <video src="images/java-build/maven-archetype-command.mp4" autoplay loop muted playsinline controls title="Create Java Project Command">
   </video>

3. Right-click on a target folder and select Create Maven Project.

   <video src="images/java-build/maven-archetype-folder.mp4" autoplay loop muted playsinline controls title="Create Maven Project Command">
   </video>

## Gradle

VS Code supports Gradle Java projects (excluding Android) through the [Gradle for Java](https://marketplace.visualstudio.com/items?itemName=vscjava.vscode-gradle) extension. This extension offers several components to enhance your Gradle Java project experience:
- Gradle Build Server: The [Gradle Build Server](https://github.com/microsoft/build-server-for-gradle) is used to import Gradle projects and delegate build tasks to the Gradle daemon, ensuring consistent project output as if running Gradle tasks from the command line.
- Visual Interface: Allows you to view and manage Gradle tasks and project dependencies, and run Gradle tasks directly within VS Code.
- Gradle Language Server: Provides an improved authoring experience for Gradle build files, including syntax highlighting, error reporting, and auto-completion.

## Gradle Build Server

By default, if you have installed the Gradle for Java extension, the Gradle Build Server is used to import Gradle projects. You can toggle the Gradle Build Server on or off by setting java.gradle.buildServer.enabled.

You can view the Gradle build output in the Build Server for Gradle (Build) output channel and trace the interactions between VS Code and the Gradle Build Server in the Build Server for Gradle (Log) output channel.
