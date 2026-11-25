---
title: "Testing Java with Visual Studio Code: TestNG"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/java/java-testing.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Testing Java with Visual Studio Code: TestNG."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-java-java-testing.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-java-java-testing-3.md
---

# Testing Java with Visual Studio Code

> Source: https://code.visualstudio.com/docs/java/java-testing.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Testing Java with Visual Studio Code: TestNG.

## TestNG

#### Maven

Add following configuration into your pom.xml:

```xml
<dependency>
  <groupId>org.testng</groupId>
  <artifactId>testng</artifactId>
  <version>(YOUR_TESTNG_VERSION)</version>
  <scope>test</scope>
</dependency>
```

#### Gradle

Make sure following lines are added in your build.gradle:

```groovy
plugins {
    java
}

dependencies {
    testImplementation('org.testng:testng:(YOUR_TESTNG_VERSION)')
}
```

#### Unmanaged folder

If your project does not use any build tools, you can enable TestNG via the Testing Explorer or by manually downloading the following JARs and adding them to the project classpath (via setting java.project.referencedLibraries, check [Dependency management](by-subject/vscode-docs/docs/vscode-docs-docs-java-java-project.md) for more information):

- [testng.jar](https://search.maven.org/search?q=g:org.testng%20AND%20a:testng)
- [jcommander.jar](https://search.maven.org/search?q=g:com.beust%20AND%20a:jcommander)
- [slf4j-api.jar](https://search.maven.org/search?q=g:org.slf4j%20AND%20a:slf4j-api)

## Run/Debug test cases

The Test Runner for Java extension will generate shortcuts (the green play button) on the left side of the class and method definition. To run the target test cases, select the green play button. You can also right-click on it to see more options.

<video src="images/java-testing/gutter-icon.mp4" autoplay loop muted playsinline controls title="Run/debug test cases">
</video>

## Testing Explorer

The Testing Explorer is a tree view to show all the test cases in your workspace. You can select the beaker button on the left-side Activity bar of Visual Studio Code to open it. You can also run/debug your test cases and view their test results from there.

<video src="images/java-testing/test-explorer.mp4" autoplay loop muted playsinline controls title="Testing Explorer">
</video>

## Customize test configurations

Sometimes you may want to customize the configuration to run your test cases. To achieve this, you can add the configuration into your workspace [settings](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md) under the section: java.test.config.

Customize test configurations

Currently the supported configurations are:

- args: Specify the command-line arguments that will be passed to the test runner.
- classPaths: The classpaths defined in this setting will be appended to the resolved classpaths.
- env: Specify the extra environment variables when running the tests via a key-value object.
- envFile: Specify the absolute path to a file containing environment variable definitions.
- modulePaths: The modulepaths defined in this setting will be appended to the resolved modulepaths.
- name: Specify the name of the configuration item. You can set the default configuration name via setting java.test.defaultConfig.
- preLaunchTask: Specify the label of a task specified in tasks.json (in the workspace's .vscode folder). The task will be launched before the start of testing.
- sourcePaths: Specify the extra source paths when debugging the tests.
- vmArgs: Specify the extra options and system properties for the JVM.
- workingDirectory: Specify the working directory when running the tests.
- testKind: Specify the targeting test framework for this test configuration. Supported values are junit, testng.
- filters: Specify the test filters.
  - tags: Specify the tags to be included or excluded. Tags having ! as the prefix will be excluded. Note: This setting only takes effect when testKind is set to junit

More details can be found on the [vscode-java-test Wiki](https://github.com/Microsoft/vscode-java-test/wiki/Run-with-Configuration).

## View test results

After running/debugging the test cases, the state of the related test items will be updated in both editor decorations and the Testing Explorer.

<video src="images/java-testing/test-result.mp4" autoplay loop muted playsinline controls title="View test results">
</video>

You can trigger the command Test: Peek Output to peek the results view. You can select the links in the stack trace to navigate to the source location.
