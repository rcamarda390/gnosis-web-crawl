---
title: "Tutorial: Get started with Visual Studio Code: Create a recipe app"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/getting-started/editor-tutorial.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Tutorial: Get started with Visual Studio Code: Create a recipe app."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-editor-tutorial.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-editor-tutorial-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-editor-tutorial-4.md
---

# Tutorial: Get started with Visual Studio Code

> Source: https://code.visualstudio.com/docs/editing/getting-started/editor-tutorial.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tutorial: Get started with Visual Studio Code: Create a recipe app.

## Create a recipe app

Replace the contents of the three files with the following fixed sample. Keeping the file names and code consistent makes it easier to follow the preview and debugging exercises.

1. Open index.html, replace its contents with the following HTML, and save the file with kb(workbench.action.files.save).

    ```html
    <!DOCTYPE html>
    <html lang="en">
    <head>
      <meta charset="UTF-8">
      <meta name="viewport" content="width=device-width, initial-scale=1.0">
      <title>Recipe list</title>
      <link rel="stylesheet" href="style.css">
      <script src="app.js" defer></script>
    </head>
    <body>
      <main>
        <h1>My recipes</h1>
        <form id="recipe-form">
          <label for="recipe-name">Recipe name</label>
          <input id="recipe-name" name="recipe-name" required>

          <label for="recipe-description">Description</label>
          <textarea id="recipe-description" name="recipe-description" required></textarea>

          <button type="submit">Add recipe</button>
        </form>
        <ul id="recipe-list" aria-live="polite"></ul>
      </main>
    </body>
    </html>
    ```

1. Open style.css, add the following CSS, and save the file.

    ```css
    :root {
      color-scheme: light dark;
      font-family: system-ui, sans-serif;
    }

    body {
      margin: 0;
      padding: 2rem;
    }

    main {
      max-width: 40rem;
      margin: 0 auto;
    }

    form {
      display: grid;
      gap: 0.75rem;
    }

    input,
    textarea,
    button {
      font: inherit;
      padding: 0.6rem;
    }

    li {
      display: flex;
      gap: 1rem;
      justify-content: space-between;
      margin-block: 1rem;
    }
    ```

1. Open app.js, add the following JavaScript, and save the file.

## Create a recipe app (cont. 1)

    ```javascript
    const form = document.querySelector('#recipe-form');
    const nameInput = document.querySelector('#recipe-name');
    const descriptionInput = document.querySelector('#recipe-description');
    const recipeList = document.querySelector('#recipe-list');

    function addRecipe(event) {
      event.preventDefault();

      const name = nameInput.value.trim();
      const description = descriptionInput.value.trim();

      if (!name || !description) {
        const emptyInput = !name ? nameInput : descriptionInput;
        emptyInput.setCustomValidity('Enter at least one non-space character.');
        emptyInput.reportValidity();
        emptyInput.addEventListener('input', () => emptyInput.setCustomValidity(''), { once: true });
        return;
      }

      const item = document.createElement('li');
      const recipeText = document.createElement('span');
      recipeText.textContent = `${name}: ${description}`;

      const deleteButton = document.createElement('button');
      deleteButton.type = 'button';
      deleteButton.textContent = 'Delete';
      deleteButton.setAttribute('aria-label', `Delete ${name}`);
      deleteButton.addEventListener('click', () => item.remove());

      item.append(recipeText, deleteButton);
      recipeList.append(item);
      form.reset();
      nameInput.focus();
    }

    form.addEventListener('submit', addRecipe);
    ```

You now have a complete app in plain local files. The textContent property displays recipe input as text instead of interpreting it as HTML.
