---
title: "Rust in Visual Studio Code: Cargo new"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/rust.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Rust in Visual Studio Code: Cargo new."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-rust.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-rust-3.md
---

# Rust in Visual Studio Code

> Source: https://code.visualstudio.com/docs/languages/rust.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Rust in Visual Studio Code: Cargo new.

## Cargo new

A good way to create your first Rust program is to use Cargo to scaffold a new project by typing cargo new. This will create a simple Hello World program along with a default Cargo.toml dependency file. You pass cargo new the folder where you'd like to create the project.

Let's create Hello World. Navigate to a folder where you'd like to create your project and type:

```bash
cargo new hello_world
```

To open your new project in VS Code, navigate into the new folder and launch VS Code via code .:

```bash
cd hello_world
code .
```

> [!NOTE]
> Enable [Workspace Trust](by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-workspace-trust.md) for the new folder as you are the author. You can enable Workspace Trust for your entire project folder parent to avoid being prompted when you create new projects by checking the option to Trust the authors of all the files in parent folder 'my_projects`.

cargo new creates a simple Hello World project with a main.rs source code file and Cargo.toml [Cargo manifest](https://doc.rust-lang.org/cargo/reference/manifest.html) file.

```
src\
    main.rs
.gitignore
Cargo.toml
```

main.rs has the program's entry function main() and prints "Hello, world!" to the console using println!.

```rust
fn main() {
    println!("Hello, world!");
}
```

This simple Hello World program doesn't have any dependencies but you would add Rust package (crate) references under [dependencies].

## Cargo build

Cargo can be used to build your Rust project. Open a new VS Code [integrated terminal](by-subject/vscode-docs/docs/vscode-docs-docs-terminal-basics.md) (kb(workbench.action.terminal.new)) and type cargo build.

```bash
cargo build
```

Cargo build output in the integrated terminal

You will now have a target\debug folder with build output including an executable called hello_world.exe.

## Running Hello World

Cargo can also be used to run your Rust project via cargo run.

```bash
cargo run
```

You can also run hello_world.exe manually in the terminal by typing .\target\debug\hello_world.

Manually running hello_world.exe output in the integrated terminal

## IntelliSense

IntelliSense features are provided by the Rust language server, [rust-analyzer](https://github.com/rust-lang/rust-analyzer/releases), which provides detailed code information and smart suggestions.

When you first open a Rust project, you can watch rust-analyzer's progress in the lower left of the Status bar. You want to wait until rust-analyzer has completely reviewed your project to get the full power of the language server.

rust-analyzer in progress status in the VS Code Status bar

### Inlay hints

One of the first things you may notice is rust-analyzer providing [inlay hints](by-subject/vscode-docs/docs/vscode-docs-docs-editing-editingevolved.md) to show inferred types, return values, named parameters in light text in the editor.

Rust program with inlay hints displayed

While inlay hints can be helpful for understanding your code, you can also configure the feature via the Editor > Inlay Hints: Enabled setting (setting(editor.inlayHints.enabled)).

### Hover information

Hovering on any variable, function, type, or keyword will give you information on that item such as documentation, signature, etc. You can also jump to the type definition in your own code or the standard Rust libraries.

Hover information for the Rust String type

### Auto completions

As you type in a Rust file, IntelliSense provides you with suggested completions and parameter hints.

Smart completion for Rust String member

> [!TIP]
> Use kb(editor.action.triggerSuggest) to trigger the suggestions manually.
