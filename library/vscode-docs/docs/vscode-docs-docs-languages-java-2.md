---
title: "Java in Visual Studio Code: Install Visual Studio Code for Java (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/java.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Java in Visual Studio Code: Install Visual Studio Code for Java (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-java.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-java-3.md
---

# Java in Visual Studio Code

> Source: https://code.visualstudio.com/docs/languages/java.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Java in Visual Studio Code: Install Visual Studio Code for Java (cont. 1).

## Install Visual Studio Code for Java (cont. 1)

> [Download VS Code](https://code.visualstudio.com/download) - If you haven't downloaded VS Code yet, quickly install for your platform (Windows, macOS, Linux).

There are also other popular Java extensions you can pick for your own needs, including:

1. [Spring Boot Extension Pack](https://marketplace.visualstudio.com/items?itemName=vmware.vscode-boot-dev-pack)
2. [Gradle for Java](https://marketplace.visualstudio.com/items?itemName=vscjava.vscode-gradle)
3. [Community Server Connectors](https://marketplace.visualstudio.com/items?itemName=redhat.vscode-community-server-connector) (for Apache Felix, Karaf, Tomcat, Jetty, etc.)
4. [Server Connector](https://marketplace.visualstudio.com/items?itemName=redhat.vscode-server-connector) (Red Hat Servers, for example Wildfly)
5. [Extension Pack for MicroProfile](https://marketplace.visualstudio.com/items?itemName=MicroProfile-Community.vscode-microprofile-pack)
6. [CheckStyle](https://marketplace.visualstudio.com/items?itemName=shengchen.vscode-checkstyle)
7. [SonarLint](https://marketplace.visualstudio.com/items?itemName=SonarSource.sonarlint-vscode)

Thanks to the great Java community around VS Code, the list doesn't end there. You can search for more Java extensions easily within VS Code:

1. Go to the Extensions view (kb(workbench.view.extensions)).
2. Filter the extensions list by typing "java".

This document describes some of the key features included in those Java extensions.

>Note: To help get you started with Java development, you can use the [Java General profile template](by-subject/vscode-docs/docs/vscode-docs-docs-configure-profiles.md) to install useful extensions. You can learn more about profiles and how they let you quickly reconfigure your editor for different programming languages and workflows at [Profiles in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-configure-profiles.md).

## Getting started

NOTE: If you are using VS Code on Windows and want to take advantage of the Windows Subsystem for Linux, see [Developing in WSL](by-subject/vscode-docs/docs/vscode-docs-docs-remote-wsl.md).

### Install a Java Development Kit (JDK)

A Java Development Kit (JDK) is a software development environment used for developing Java applications. In order to run Java within Visual Studio Code, you need to install a JDK. The [Extension Pack for Java](https://marketplace.visualstudio.com/items?itemName=vscjava.vscode-java-pack) supports Java version 1.8 or above.

We recommend you to consider installing the JDK from one of these sources:

* [Amazon Corretto](https://aws.amazon.com/corretto)
* [Azul Zulu](https://www.azul.com/downloads/?package=jdk)
* [Eclipse Adoptium's Temurin](https://adoptium.net/)
* [IBM Semeru Runtimes](https://developer.ibm.com/languages/java/semeru-runtimes)
* [Microsoft Build of OpenJDK](https://www.microsoft.com/openjdk)
* [Oracle Java SE](https://www.oracle.com/java/technologies/javase-downloads.html)
* [Red Hat build of OpenJDK](https://developers.redhat.com/products/openjdk/download)
* [SapMachine](https://sapmachine.io)

> Note: If you have multiple JDKs installed and need to use a specific JDK version for your projects, see [Configure Runtime for Projects](by-subject/vscode-docs/docs/vscode-docs-docs-java-java-project.md). To enable Java preview features, see [How can I use VS Code with new Java versions](by-subject/vscode-docs/docs/vscode-docs-docs-java-java-faq.md).

For developers new to Java or new to VS Code, we do provide some tips in our extensions. Once you've installed the [Extension Pack for Java](https://marketplace.visualstudio.com/items?itemName=vscjava.vscode-java-pack), you can see the tips using the Java: Tips for Beginners command from the Command Palette in VS Code.

Open the Command Palette (kb(workbench.action.showCommands)) and type "java tips" to select the command.

Java Getting Started
