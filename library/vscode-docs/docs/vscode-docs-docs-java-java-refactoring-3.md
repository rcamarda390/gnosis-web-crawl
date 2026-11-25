---
title: "Java refactoring and Source Actions: Extract to method"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/java/java-refactoring.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Java refactoring and Source Actions: Extract to method."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-java-java-refactoring.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-java-java-refactoring-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-java-java-refactoring-4.md
---

# Java refactoring and Source Actions

> Source: https://code.visualstudio.com/docs/java/java-refactoring.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Java refactoring and Source Actions: Extract to method.

## Extract to method

Creates a new method containing the statements or expressions currently selected and replaces the selection with a reference to the new method. This feature is useful for cleaning up lengthy, cluttered, or overly complicated methods.

#### Examples

Let's extract the expression height * width to a new method.

##### Before

```java
public void method() {
  int height = 1;
  int width = 2;
  int area = height * width;
}
```

##### After

```java
public void method() {
  int height = 1;
  int width = 2;
  int area = getArea(height, width);
}

private int getArea(int height, int width) {
  return height * width;
}
```

<video src="images/java-refactoring/refactor.mp4" autoplay loop muted playsinline controls title="Extract to method">
</video>

> Also see: Inline method

## Extract to local variable

Creates a new variable assigned to the expression currently selected and replaces the selection with a reference to the new variable.

#### Examples

Let's extract the expression platform.equalsIgnoreCase("MAC") to a new variable.

##### Before

```java
public void method() {
  if (platform.equalsIgnoreCase("MAC")) {
    // do something
  }
}
```

##### After

```java
public void method() {
  boolean isMac = platform.equalsIgnoreCase("MAC");
  if (isMac) {
    // do something
  }
}
```

<video src="images/java-refactoring/extract-local-variable.mp4" autoplay loop muted playsinline controls title="Extract to local variable">
</video>

After the extraction, you can also perform a rename in the same transaction.

<video src="images/java-refactoring/extract-rename.mp4" autoplay loop muted playsinline controls title="Rename local variable after extraction">
</video>

> Also see: Inline local variable

## Inline constant

Replaces a constant reference with its defined value.

#### Examples

Let's replace the constant PI to its defined value: 3.14.

##### Before

```java
private static final double PI = 3.14;

public double getArea(double r) {
  return PI * r * r;
}
```

##### After

```java
private static final double PI = 3.14;

public double getArea(double r) {
  return 3.14 * r * r;
}
```

> Also see: Extract to constant

## Inline local variable

Replaces redundant variable usage with its initializer.

#### Examples

Let's replace the variable isMac directly to the boolean expression.

##### Before

```java
public void method() {
  boolean isMac = platform.equalsIgnoreCase("MAC");
  if (isMac) {
    // do something
  }
}
```

##### After

```java
public void method() {
  if (platform.equalsIgnoreCase("MAC")) {
    // do something
  }
}
```

> Also see: Extract to local variable

## Inline method

Replaces calls to the method with the method’s body.

#### Example

Let's replace the method getArea(int height, int width) directly to the expression height * width.

##### Before

```java
public void method() {
  int height = 1;
  int width = 2;
  int area = getArea(height, width);
}

private int getArea(int height, int width) {
  return height * width;
}
```

##### After

```java
public void method() {
  int height = 1;
  int width = 2;
  int area = height * width;
}
```

<video src="images/java-refactoring/inline.mp4" autoplay loop muted playsinline controls title="Replace calls to the method with method's body">
</video>

> Also see: Extract to method

## Invert conditions

Inverts the boolean expression in the conditions.

#### Example

Let's invert the boolean expression in the if statement.

##### Before

```java
public void method(int value) {
  if (value > 5 && value < 15) {
    // do something
  }
}
```

##### After

```java
public void method(int value) {
  if (value <= 5 || value >= 15) {
    // do something
  }
}
```
