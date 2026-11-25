---
title: "Java refactoring and Source Actions"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/java/java-refactoring.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Java refactoring and Source Actions."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-java-java-refactoring-2.md
---

# Java refactoring and Source Actions

> Source: https://code.visualstudio.com/docs/java/java-refactoring.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Java refactoring and Source Actions.

Visual Studio Code provides many options to refactor your source code as well as Source Actions to generate code and fix issues while you're coding. To access them, click on the light bulb 💡 whenever you see it. Or right-click the editor view and pick Source Action....

## List of Supported Code Actions

- Refactoring
  - Assign to variable
  - Convert anonymous to nested class
  - Convert to anonymous class creation
  - Convert to enhanced for loop
  - Convert to lambda expression
  - Convert to static import
  - Extract refactorings
    - Extract to constant
    - Extract to field
    - Extract to method
    - Extract to local variable
  - Inline refactorings
    - Inline constant
    - Inline local variable
    - Inline method
  - Invert boolean
    - Invert conditions
    - Invert local variable
  - Move
  - Rename
  - Type change
    - Change resolved type to var type
    - Change var type to resolved type
- Source Actions
  - Generate constructors
  - Generate delegate methods
  - Override/implement methods
  - Organize imports
  - Generate getters and setters
  - Generate hashCode() and equals()
  - Generate toString()
  - Change modifiers to final where possible
- Other Code Actions supported
  - Fix non-accessible reference
  - Create non-existing package
  - More...

## Refactoring

The goal of the Java program refactoring is to make system-wide code changes without affecting behavior of the program. The Java Language Support for VS Code provides many easily accessible refactoring options.

## Invoke refactoring

Refactoring commands are available from the context menu of the editor. Select the element you want to refactor, right-click to open the context menu, and choose Refactor...:

Invoke Refactoring

Then you will see all the available refactoring options.

## Assign to variable

Assigns an expression to a local variable or a field.

#### Example

##### Before

```java
Arrays.asList("apple", "lemon", "banana");
```

##### After

```java
List<String> fruits = Arrays.asList("apple", "lemon", "banana");
```

It can also be used to assign a parameter to a new field for unused parameter(s) in a constructor.

<video src="images/java-refactoring/assign-to-field.mp4" autoplay loop muted playsinline controls title="Assign a parameter to a new field">
</video>

## Convert anonymous to nested class

Converts an anonymous inner class to a member class.

#### Example

Let's convert the anonymous class Interface(){...} to a member of the class Clazz.

##### Before

```java
public class Clazz {
  public Interface method() {
    final boolean isValid = true;
    return new Interface() {
      public boolean isValid() {
        return isValid;
      }
    };
  }
}
```

##### After

```java
public class Clazz {
  private final class MyInterface extends Interface {
    private final boolean isValid;

    private MyInterface(boolean isValid) {
      this.isValid = isValid;
    }

    public boolean isValid() {
      return isValid;
    }
  }

  public Interface method() {
    final boolean isValid = true;
    return new MyInterface(isValid);
  }
}
```
