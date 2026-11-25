---
title: "Java refactoring and Source Actions: Invert local variable"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/java/java-refactoring.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Java refactoring and Source Actions: Invert local variable."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-java-java-refactoring.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-java-java-refactoring-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-java-java-refactoring-5.md
---

# Java refactoring and Source Actions

> Source: https://code.visualstudio.com/docs/java/java-refactoring.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Java refactoring and Source Actions: Invert local variable.

## Invert local variable

Inverts the local boolean variable.

#### Example

Let's invert the variable valid.

##### Before

```java
public void method(int value) {
  boolean valid = value > 5 && value < 15;
}
```

##### After

```java
public void method(int value) {
  boolean notValid = value <= 5 || value >= 15;
}
```

<video src="images/java-refactoring/invert-variable.mp4" autoplay loop muted playsinline controls title="Invert local variable">
</video>

## Move

Moves the selected elements and corrects all references to the elements (also in other files). Available actions are:

- Move class to another package
- Move static or instance method to another class
- Move inner class to a new file

#### Example

Let's move the static method print() from class Office to class Printer.

##### Before

```java
public class Office {
  public static void main(String[] args) {
    print();
  }

  public static void print() {
    System.out.println("This is printer");
  }

  static class Printer { }
}
```

##### After

```java
public class Office {
  public static void main(String[] args) {
    Printer.print();
  }

  static class Printer {
    public static void print() {
      System.out.println("This is printer");
    }
  }
}
```

Move refactoring on a static method if it is used more in another class than in its own class.

<video src="images/java-refactoring/move-static-method.mp4" autoplay loop muted playsinline controls title="Refactoring on a static method">
</video>

Move a class to another package. Currently, move refactoring is not supported from the File Explorer.

<video src="images/java-refactoring/move-class.mp4" autoplay loop muted playsinline controls title="Move a class to another package">
</video>

Move an inner class to a new file.

<video src="images/java-refactoring/move-inner-type.mp4" autoplay loop muted playsinline controls title="Move an inner class to a new File">
</video>

## Rename

Default shortcut: kb(editor.action.rename)

Renames the selected element and corrects all references to the elements (also in other files).

#### Example

Let's rename the class Foo to Bar

##### Before

```java
public class Foo {
  // ...
}

public void myMethod() {
  Foo myClass = new Foo();
}
```

##### After

```java
public class Bar {
  // ...
}

public void myMethod() {
  Bar myClass = new Bar();
}
```

The shortcut to invoke the Rename refactoring is kb(editor.action.rename). When you invoke the shortcut on an identifier in the editor, a small box displays within the editor itself where you can change the identifier name. When you press kbstyle(Enter), all references to that identifier are changed too.

<video src="images/java-refactoring/rename.mp4" autoplay loop muted playsinline controls title="Shortcut to invoke the Rename refactoring">
</video>

Rename refactoring is also supported from the File Explorer for folders and files. After requesting the change, a preview of impacted files will be provided and you can decide how to apply those changes.

Rename from Explorer

## Change resolved type to var type

Uses var to declare local variables.

#### Example

##### Before

```java
String s = "";
```

##### After

```java
var s = "";
```

> Also see: Change var type to resolved type

## Change var type to resolved type

Uses the resolved type to declare local variables.

#### Example

##### Before

```java
var s = "";
```

##### After

```java
String s = "";
```

> Also see: Change resolved type to var type

## Source Actions

Source Actions could be used to generate common code structures and recurring elements. Some of them are Quick Fixes that help you fix code issues on the fly.

## Generate constructors

Add a constructor for the class.

<video src="images/java-refactoring/generate-constructor.mp4" autoplay loop muted playsinline controls title="Generate constructors">
</video>

## Generate delegate methods

Generate delegate methods

<video src="images/java-refactoring/generate-delegate-methods.mp4" autoplay loop muted playsinline controls title="Generate delegate methods">
</video>
