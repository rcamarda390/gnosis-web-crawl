---
title: "Managing Java Projects in VS Code: Change JDK for unmanaged folders"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/java/java-project.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Managing Java Projects in VS Code: Change JDK for unmanaged folders."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-java-java-project.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-java-java-project-3.md
---

# Managing Java Projects in VS Code

> Source: https://code.visualstudio.com/docs/java/java-project.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Managing Java Projects in VS Code: Change JDK for unmanaged folders.

## Change JDK for unmanaged folders

To change the JDK for unmanaged folders (without any build tools), you can select the <span class="codicon codicon-edit"></span> button. It will list all the JDKs and you can select one for your unmanaged folders.

## Download JDKs

If you want to download a new JDK, you can click the download link, or trigger the command Java: Install New JDK in Command Palette (kb(workbench.action.showCommands)). It will open a new view guiding you to download JDKs.

Download-jdk

> Note: To enable Java preview features, see [How can I use VS Code with new Java versions](by-subject/vscode-docs/docs/vscode-docs-docs-java-java-faq.md).

## Configure classpath for unmanaged folders

The Project Management for Java extension provides a user interface to configure the classpath for unmanaged folders. The classpath can be set manually in the classpath configuration page. You can open it by executing the Java: Configure Classpath command from the Command Palette (kb(workbench.action.showCommands)).

configure classpath

In some rare cases, you may need to clean the Java workspace by executing the Java: Clean Java Language Server Workspace command from the Command Palette (kb(workbench.action.showCommands)) to let the language server rebuild your dependencies.

## Add a Maven dependency

For Maven project, you can add a dependency by clicking the + icon next to Maven Dependencies node in project view.

add maven dependency

## Manage dependencies for unmanaged folder

If your project is an unmanaged folder without any build tools. You can manage the dependencies by clicking the + icon or the - icon on the Referenced Libraries
node or the items under it, or you can just directly drag your jar libraries to the node Referenced Libraries

manage referenced libraries

> You can also manage the dependencies in the classpath configuration page. See: Configure classpath for unmanaged folder

Behind the scene, there's a setting java.project.referencedLibraries in settings.json. Below are details on how to customize this setting.

Include libraries

The libraries to reference are described using a set of glob patterns.

For example:

```json
"java.project.referencedLibraries": [
    "library/**/*.jar",
    "/home/username/lib/foo.jar"
]
```

The settings above will add all .jar files in workspace's library folder along with foo.jar from a specified absolute path to the project's external dependencies.

The referenced libraries are then watched by VS Code, and the project will be refreshed if there is a change to any of these dependent files.

By default, VS Code will reference all JAR files in workspace's lib directory using the glob pattern lib/**/*.jar.

Exclude some libraries

If you want to exclude some libraries from the project, you can expand java.project.referencedLibraries to use include/exclude fields and add an exclude glob pattern:

```json
"java.project.referencedLibraries": {
    "include": [
        "library/**/*.jar",
        "/home/username/lib/foo.jar"
    ],
    "exclude": [
        "library/sources/**"
    ]
}
```

In the example above, any binary JAR files in the library/sources folder are ignored as the project's external dependencies.

Attach source jars

By default, a referenced {binary}.jar will try to search {binary}-sources.jar under the same directory, and attach it as source if one match is found.

## Manage dependencies for unmanaged folder (cont. 1)

If you want to manually specify a JAR file as a source attachment, you can provide a key-value map in the sources field:

```json
"java.project.referencedLibraries": {
    "include": [
        "library/**/*.jar",
        "/home/username/lib/foo.jar"
    ],
    "exclude": [
        "library/sources/**"
    ],
    "sources": {
        "library/bar.jar": "library/sources/bar-src.jar"
    }
}
```

In this way, bar-src.jar is attached to bar.jar as its source.
