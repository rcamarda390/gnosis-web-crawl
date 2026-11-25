---
title: "Java refactoring and Source Actions: Convert to anonymous class creation"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/java/java-refactoring.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Java refactoring and Source Actions: Convert to anonymous class creation."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-java-java-refactoring.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-java-java-refactoring-3.md
---

# Java refactoring and Source Actions

> Source: https://code.visualstudio.com/docs/java/java-refactoring.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Java refactoring and Source Actions: Convert to anonymous class creation.

## Convert to anonymous class creation

Converts lambda expression to anonymous class creation.

#### Example

The variable runnable is assigned with a lambda expression. Let's convert it to an anonymous class creation.

##### Before

```java
public void method() {
  Runnable runnable = () -> {
    // do something
  };
}
```

##### After

```java
public void method() {
  Runnable runnable = new Runnable() {
    @Override
    public void run() {
      // do something
    }
  };
}
```

> Also see: Convert to lambda expression

## Convert to enhanced for loop

Converts the simple for loop to for-each style.

#### Example

##### Before

```java
public void order(String[] books) {
  for (int i = 0; i < books.length; i++) {
    // do something
  }
}
```

##### After

```java
public void order(String[] books) {
  for (String book : books) {
    // do something
  }
}
```

<video src="images/java-refactoring/convert-for-loop.mp4" autoplay loop muted playsinline controls title="Convert to enhanced for loop">
</video>

## Convert to lambda expression

Converts an anonymous class creation to the lambda expression.

#### Example

Let's convert the anonymous class Runnable(){...} to a lambda expression.

##### Before

```java
public void method() {
  Runnable runnable = new Runnable(){
    @Override
    public void run() {
      // do something
    }
  };
}
```

##### After

```java
public void method() {
    Runnable runnable = () -> {
      // do something
    };
  }
```

> Also see: Convert to anonymous class creation

## Convert to static import

Converts the field or method to static import.

#### Example

Let's transform the Assert.assertEquals() invocation to a static import.

##### Before

```java
import org.junit.Assert;
...
public void test() {
  Assert.assertEquals(expected, actual);
}
```

##### After

```java
import static org.junit.Assert.assertEquals;
...
public void test() {
  assertEquals(expected, actual);
}
```

<video src="images/java-refactoring/convert-static-imports.mp4" autoplay loop muted playsinline controls title="Convert to static import">
</video>

## Extract to constant

Creates a static final field from the selected expression and substitutes a field reference, then rewrites other places where the same expression occurs.

#### Examples

Let's extract the value of π: 3.14 to a constant.

##### Before

```java
public double getArea(double r) {
  return 3.14 * r * r;
}
```

##### After

```java
private static final double PI = 3.14;

public double getArea(double r) {
  return PI * r * r;
}
```

> Also see: Inline constant

## Extract to field

Declares a new field and initializes it with the selected expression. The original expression is replaced with the usage of the field.

#### Examples

Let's extract the variable area to a field of the class Square.

##### Before

```java
class Square {
  public void calculateArea() {
    int height = 1;
    int width = 2;
    int area = height * width;
  }
}
```

##### After

```java
class Square {
  private int area;

  public void calculateArea() {
    int height = 1;
    int width = 2;
    area = height * width;
  }
}
```

<video src="images/java-refactoring/extract-field.mp4" autoplay loop muted playsinline controls title="Extract to field">
</video>

When selecting a variable declaration, convert the variable to field.

<video src="images/java-refactoring/convert-field.mp4" autoplay loop muted playsinline controls title="Convert the variable to field">
</video>
