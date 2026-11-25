---
title: "Django Tutorial in Visual Studio Code: Use the database through the models (cont. 4)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/tutorial-django.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Django Tutorial in Visual Studio Code: Use the database through the models (cont. 4)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-django.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-django-16.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-django-18.md
---

# Django Tutorial in Visual Studio Code

> Source: https://code.visualstudio.com/docs/python/tutorial-django.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Django Tutorial in Visual Studio Code: Use the database through the models (cont. 4).

## Use the database through the models (cont. 4)

    ```python
    # Remove the old home function if you want; it's no longer used

    class HomeListView(ListView):
        """Renders the home page, with a list of all messages."""
        model = LogMessage

        def get_context_data(self, **kwargs):
            context = super(HomeListView, self).get_context_data(**kwargs)
            return context
    ```

1. In the app's urls.py, import the data model:

    ```python
    from hello.models import LogMessage
    ```

1. Also in urls.py, make a variable for the new view, which retrieves the five most recent LogMessage objects in descending order (meaning that it queries the database), and then provides a name for the data in the template context (message_list), and identifies the template to use:

    ```python
    home_list_view = views.HomeListView.as_view(
        queryset=LogMessage.objects.order_by("-log_date")[:5],  # :5 limits the results to the five most recent
        context_object_name="message_list",
        template_name="hello/home.html",
    )
    ```

1. In urls.py, modify the path to the home page to use the home_list_view variable:

    ```python
        # Replace the existing path for ""
        path("", home_list_view, name="home"),
    ```

1. Start the app and open a browser to the home page, which should now display messages:

Django tutorial: app home page displaying message from the database

1. Stop the app when you're done.

## Use the debugger with page templates

As shown in the previous section, page templates can contain procedural directives like {% for message in message_list %} and {% if message_list %}, rather than only passive, declarative elements like {% url %} and {% block %}. As a result, you can have programming errors inside templates as with any other procedural code.

Fortunately, the Python Extension for VS Code provides template debugging when you have "django": true in the debugging configuration (as you do already). The following steps demonstrate this capability:

1. In templates/hello/home.html, set breakpoints on both the {% if message_list %} and {% for message in message_list %} lines, as indicated by the yellow arrows in the image below:

Django tutorial: breakpoints set in a Django page template

1. Run the app in the debugger and open a browser to the home page. (If you're already running the debugger, you don't have to restart the app after setting breakpoints; just refresh the page.) Observe that VS Code breaks into the debugger in the template on the {% if %} statement and shows all the context variables in the Variables pane:

Django tutorial: debugger stopped at breakpoints in the page template

1. Use the Step Over (kb(workbench.action.debug.stepOver)) command to step through the template code. Observe that the debugger steps over all declarative statements and pauses at any procedural code. For example, stepping through the {% for message in message_list %} loops lets you examine each value in message and lets you step to lines like <td>\{{ message.log_date | date:'d M Y' }}</td>.

1. You can also work with variables in the Debug Console panel. (Django filters like date, however, are not presently available in the console.)

1. When you're ready, select Continue (kb(workbench.action.debug.continue)) to finish running the app and view the rendered page in the browser. Stop the debugger when you're done.

## Optional activities

The following sections describe additional steps that you might find helpful in your work with Python and Visual Studio Code.
