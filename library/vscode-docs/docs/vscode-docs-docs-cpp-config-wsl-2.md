---
title: "Using C++ and WSL in VS Code: Run VS Code in WSL"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/cpp/config-wsl.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Using C++ and WSL in VS Code: Run VS Code in WSL."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-cpp-config-wsl.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-cpp-config-wsl-3.md
---

# Using C++ and WSL in VS Code

> Source: https://code.visualstudio.com/docs/cpp/config-wsl.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Using C++ and WSL in VS Code: Run VS Code in WSL.

## Run VS Code in WSL

Navigate to your helloworld project folder and launch VS Code from the WSL terminal with code .:

```bash
cd $HOME/projects/helloworld
code .
```

You'll see a message about "Installing VS Code Server". VS Code is downloading and installing a small server on the Linux side that the desktop VS Code will then talk to. VS Code will then start and open the helloWorld folder. The File Explorer shows that VS Code is now running in the context of WSL with the title bar WSL: Ubuntu.

File Explorer in WSL

You can also tell the remote context from the Status bar.

Remote context in the Status bar

If you click on the Remote Status bar item, you will see a dropdown of Remote commands appropriate for the session. For example, if you want to end your session running in WSL, you can select the Close Remote Connection command from the dropdown. Running code . from your WSL command prompt will restart VS Code running in WSL.

The code . command opened VS Code in the current working folder, which becomes your "workspace". As you go through the tutorial, you will see three files created in a .vscode folder in the workspace:

- c_cpp_properties.json (compiler path and IntelliSense settings)
- tasks.json (build instructions)
- launch.json (debugger settings)

## Add a source code file

In the File Explorer title bar, select the New File button and name the file helloworld.cpp.

New File title bar button

### Install the C/C++ extension

Once you create the file and VS Code detects it is a C++ language file, you may be prompted to install the [Microsoft C/C++ extension](https://marketplace.visualstudio.com/items?itemName=ms-vscode.cpptools) if you don't already have it installed.

C++ extension notification

Choose Install and then Reload Required when the button is displayed in the Extensions view to complete installing the C/C++ extension.

If you already have C/C++ language extensions installed locally in VS Code, you'll need to go to the Extensions view (kb(workbench.view.extensions)) and install those extensions into WSL. Locally installed extensions can be installed into WSL by selecting the Install in WSL button and then Reload Required.

Install in WSL button

### Add hello world source code

Now paste in this source code:

   ```cpp
   #include <iostream>
   #include <vector>
   #include <string>

   using namespace std;

   int main()
   {
      vector<string> msg {"Hello", "C++", "World", "from", "VS Code", "and the C++ extension!"};

      for (const string& word : msg)
      {
         cout << word << " ";
      }
      cout << endl;
   }
   ```

Now press kb(workbench.action.files.save) to save the file. Notice how the file you just added appears in the File Explorer view (kb(workbench.view.explorer)) in the side bar of VS Code:

File Explorer

You can also enable [Auto Save](by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics.md) to automatically save your file changes, by checking Auto Save in the main File menu.

The Activity Bar on the far left lets you open different views such as Search, Source Control, and Run. You'll look at the Run view later in this tutorial. You can find out more about the other views in the VS Code [User Interface documentation](by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-userinterface.md).

## Explore IntelliSense

In your new helloworld.cpp file, hover over vector or string to see type information. After the declaration of the msg variable, start typing msg. as you would when calling a member function. You should immediately see a completion list that shows all the member functions, and a window that shows the type information for the msg object:

Statement completion IntelliSense

You can press the kbstyle(Tab) key to insert the selected member; then, when you add the opening parenthesis, you will see information about any arguments that the function requires.
