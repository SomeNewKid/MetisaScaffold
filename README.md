# Metisa Scaffold

Metisa Scaffold is a GitHub template for Python CLI projects that run as AI
agent workloads in a Metisa sandbox. The starter workload prints
`Hello from Metisa Scaffold.` and exits successfully.

## Create a project from the template

1. Open [SomeNewKid/MetisaScaffold](https://github.com/SomeNewKid/MetisaScaffold)
   on GitHub.
2. Above the file list, click **Use this template**, then select
   **Create a new repository**.
3. Choose the owner, enter a repository name, and select the visibility.
4. Click **Create repository from template**.
5. On the new repository's page, open **Code** and copy its clone URL. Clone
   that repository to begin development locally.

Your new repository starts with a copy of the template's default branch files
in a fresh initial commit. Develop your workload in the new repository.

## Set up and run

From the repository root in PowerShell, use Python 3.11 to create the development
environment and run the CLI with a prompt ID.

```powershell
.\scripts\setup-dev.ps1
.\.venv\Scripts\python.exe -m metisa_scaffold "PROMPT-001"
```

## Run development checks

```powershell
.\scripts\check.ps1
```
