---
title: "Data Science in VS Code tutorial"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/datascience/data-science-tutorial.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Data Science in VS Code tutorial."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-datascience-data-science-tutorial-2.md
---

# Data Science in VS Code tutorial

> Source: https://code.visualstudio.com/docs/datascience/data-science-tutorial.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Data Science in VS Code tutorial.

This tutorial demonstrates using Visual Studio Code and the Microsoft Python extension with common data science libraries to explore a basic data science scenario. Specifically, using passenger data from the Titanic, you will learn how to set up a data science environment, import and clean data, create a machine learning model for predicting survival on the Titanic, and evaluate the accuracy of the generated model.

## Prerequisites

The following installations are required for the completion of this tutorial. Make sure to install them if you haven't already.

- [Visual Studio Code](https://code.visualstudio.com/)
- The [Python extension for VS Code](https://marketplace.visualstudio.com/items?itemName=ms-python.python) and [Jupyter extension for VS Code](https://marketplace.visualstudio.com/items?itemName=ms-toolsai.jupyter) from the Visual Studio Marketplace. For more details on installing extensions, see [Extension Marketplace](by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-marketplace.md). Both extensions are published by Microsoft.

- [Miniconda with latest Python](https://docs.anaconda.com/miniconda/)

   > Note: If you already have the full Anaconda distribution installed, you don't need to install Miniconda. Alternatively, if you'd prefer not to use Anaconda or Miniconda, you can create a Python virtual environment and install the packages needed for the tutorial using pip. If you go this route, you will need to install the following packages: pandas, jupyter, seaborn, scikit-learn, keras, and tensorflow.
   > ```sh
   > python -m pip install pandas jupyter seaborn scikit-learn keras tensorflow
   > ```

## Set up a data science environment

Visual Studio Code and the Python extension provide a great editor for data science scenarios. With native support for Jupyter notebooks combined with Anaconda, it's easy to get started. In this section, you will create a workspace for the tutorial, create an Anaconda environment with the data science modules needed for the tutorial, and create a Jupyter notebook that you'll use for creating a machine learning model.

1. Begin by creating an Anaconda environment for the data science tutorial. Open an Anaconda command prompt and run conda create -n myenv python=3.10 pandas jupyter seaborn scikit-learn keras tensorflow to create an environment named myenv. For additional information about creating and managing Anaconda environments, see the [Anaconda documentation](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html).

2. Next, create a folder in a convenient location to serve as your VS Code workspace for the tutorial, name it hello_ds.

3. Open the project folder in VS Code by running VS Code and using the File > Open Folder command. You can safely trust opening the folder, since you created it.

4. Once VS Code launches, create the Jupyter notebook that will be used for the tutorial. Open the Command Palette (kb(workbench.action.showCommands)) and select Create: New Jupyter Notebook.

Creating a new Jupyter Notebook

   > Note: Alternatively, from the VS Code File Explorer, you can use the New File icon to create a Notebook file named hello.ipynb.

5. Save the file as hello.ipynb using File > Save As....

6. After your file is created, you should see the open [Jupyter notebook](https://jupyter.org/) in the notebook editor. For additional information about native Jupyter notebook support, you can read the [Jupyter Notebooks](by-subject/vscode-docs/docs/vscode-docs-docs-datascience-jupyter-notebooks.md) topic.

Viewing a new Jupyter Notebook

7. Now select Select Kernel at the top right of the notebook.

Selecting a Jupyter Notebook Kernel

## Set up a data science environment (cont. 1)

8. Choose the Python environment you created above in which to run your kernel.

Choose a kernel from created environment

9. To manage your environment from VS Code's integrated terminal, open it up with (kb(workbench.action.terminal.toggleTerminal)). If your environment is not activated, you can do so as you would in your terminal (conda activate myenv).
