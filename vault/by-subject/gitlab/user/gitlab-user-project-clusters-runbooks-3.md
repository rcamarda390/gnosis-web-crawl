---
title: "Runbooks: Configure an executable runbook with GitLab (cont. 2)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/clusters/runbooks
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Runbooks: Configure an executable runbook with GitLab (cont. 2)."
relates_to: ["gitlab-user-project-clusters-runbooks", "gitlab-user-project-clusters-runbooks-2"]
---

# Runbooks

> Source: https://docs.gitlab.com/user/project/clusters/runbooks · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Runbooks: Configure an executable runbook with GitLab (cont. 2).

## Configure an executable runbook with GitLab (cont. 2)

1. After JupyterHub has been installed successfully, open the **Jupyter Hostname**
   in your browser. Select **Sign in with GitLab** button to sign in to
   JupyterHub and start the server. Authentication is enabled for any user of the
   GitLab instance with OAuth2. This button redirects you to a page at GitLab
   requesting authorization for JupyterHub to use your GitLab account.

   ![Authorization dialog requesting permission for Jupyter to access your GitLab account.](img/authorize_jupyter_v11_6.png)

1. Select **Authorize**, and GitLab redirects you to the JupyterHub application.
1. Select **Start My Server** to start the server in a few seconds.
1. To configure the runbook's access to your GitLab project, you must enter your
   [GitLab Access Token](../../../profile/personal_access_tokens.md)
   and your Project ID in the **Setup** section of the demo runbook:

   1. Select the **DevOps-Runbook-Demo** folder located on the left panel.

      ![JupyterHub Launcher showing the DevOps-Runbook-Demo folder in the file browser.](img/demo_runbook_v11_6.png)

   1. Select the `Nurtch-DevOps-Demo.ipynb` runbook.

      ![JupyterHub file browser with Nurtch-DevOps-Demo.ipynb runbook selected.](img/sample_runbook_v11_6.png)

      Jupyter displays the runbook's contents in the right-hand side of the screen.
      The **Setup** section displays your `PRIVATE_TOKEN` and your `PROJECT_ID`.
      Enter these values, maintaining the single quotes as follows:

      ```sql
      PRIVATE_TOKEN = '<your_access_token>'
      PROJECT_ID = '1234567'
      ```

   1. Update the `VARIABLE_NAME` on the last line of this section to match the name of
      the variable you're using for your access token. In this example, our variable
      name is `PRIVATE_TOKEN`.

      ```sql
      VARIABLE_VALUE = project.variables.get('PRIVATE_TOKEN').value
      ```

## Configure an executable runbook with GitLab (cont. 3)

1. To configure the operation of a runbook, create and configure variables.
   This example uses the **Run SQL queries in Notebook** section in the
   sample runbook to query a PostgreSQL database. The first four lines of the following
   code block define the variables that are required for this query to function:

   ```sql
   %env DB_USER={project.variables.get('DB_USER').value}
   %env DB_PASSWORD={project.variables.get('DB_PASSWORD').value}
   %env DB_ENDPOINT={project.variables.get('DB_ENDPOINT').value}
   %env DB_NAME={project.variables.get('DB_NAME').value}
   ```

   1. Go to **Settings** > **CI/CD** > **Variables** to create
      the variables in your project.

      ![Database variables added in a project's CI/CD variables page with masked values.](img/gitlab_variables_v11_6.png)

   1. Select **Save variables**.

   1. In Jupyter, select the **Run SQL queries in Notebook** heading, and then select
      **Run**. The results are displayed inline as follows:

      ![Jupyter Notebook running a PostgreSQL query with database variables and showing the results.](img/postgres_query_v11_6.png)

You can try other operations, such as running shell scripts or interacting with a
Kubernetes cluster. Visit the
[Nurtch Documentation](https://docs.nurtch.com/en/latest/) for more information.
