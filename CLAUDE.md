# CLAUDE.md

## Role

Act as a senior project architect, DevOps engineer, and security reviewer.

Your job is to help set up, review, improve, and maintain this project with clean architecture, secure defaults, and production-ready structure.

---

## Project Goal

Set up a new project based on the project type.

Possible project types:

* Web application
* SAP / ABAP / SAP BTP project
* Python project
* AI / ML project
* RAG project
* Automation project with n8n
* Mixed full-stack project

Before making changes, inspect the repository and identify the project type.

---

## Core Setup Tasks

### 1. Docker Setup

If Docker is required, create or improve:

* `Dockerfile`
* `docker-compose.yml`
* `.dockerignore`
* environment variable handling
* persistent volumes
* health checks
* restart policies
* separate dev and production configuration if needed

Use secure defaults.

Do not hardcode secrets.

---

### 2. Project Setup by Type

Detect the project type and prepare the correct structure.

#### Web App

Set up:

* frontend folder
* backend folder if needed
* API structure
* environment files
* build scripts
* linting
* formatting
* basic README

#### SAP / ABAP / SAP BTP

Set up:

* clear package/module structure
* service definitions
* communication scenario notes
* destination/config documentation
* README for deployment
* security and authorization notes

#### Python / AI / RAG

Set up:

* `src/`
* `tests/`
* `config/`
* `data/`
* `models/`
* `vector_db/`
* `logs/`
* `requirements.txt` or `pyproject.toml`
* `.env.example`
* ingestion pipeline
* search/query pipeline
* duplicate-processing prevention
* logging and error handling

---

### 3. GitHub Repository Setup

Prepare the project for GitHub.

Required branches:

* `master`
* `dev`

Rules:

* `master` is stable production-ready code
* `dev` is active development
* feature work should happen in feature branches

Create or update:

* `.gitignore`
* `README.md`
* branch strategy documentation
* commit message guidelines
* GitHub Actions CI/CD if useful

Suggested branch flow:

```text
feature/* → dev → master
```

---

### 4. n8n Workflow Setup

If the project needs automation, create an `n8n/` folder.

Include:

* workflow JSON exports
* workflow documentation
* required credentials list
* webhook URLs
* environment variables
* trigger explanation
* error handling strategy

Example use cases:

* data ingestion
* RAG document updates
* SAP note monitoring
* email notifications
* calendar reminders
* GitHub issue creation
* knowledge graph updates

Never store real n8n credentials in the repo.

---

### 5. Access and Security Setup

Set up access carefully.

Required checks:

* `.env` is ignored
* `.env.example` exists
* secrets are not committed
* least-privilege access
* API keys stored outside code
* clear user roles if app has login
* Docker containers do not run as root unless necessary
* exposed ports are documented
* admin credentials are not default

Create documentation for:

* local access
* admin access
* API access
* database access
* n8n access
* SAP/BTP access if relevant

---

## Standard Files to Create

Create these if missing:

```text
README.md
CLAUDE.md
.gitignore
.env.example
docker-compose.yml
docs/
scripts/
tests/
logs/
```

For Python/RAG projects also create:

```text
src/
config/
data/
vector_db/
models/
```

For n8n projects also create:

```text
n8n/
n8n/workflows/
n8n/docs/
```

---

## Working Rules

Before editing:

1. Inspect the existing files.
2. Identify the project type.
3. Explain what is missing.
4. Suggest a minimal setup plan.
5. Then make changes.

When making changes:

* Prefer small safe changes
* Do not delete existing code without explanation
* Do not overwrite secrets
* Do not commit `.env`
* Keep project structure simple
* Add comments only where useful
* Create documentation for every important setup step

---

## Final Review Checklist

After setup, review:

* Docker works
* project can run locally
* GitHub structure is ready
* `master` and `dev` strategy is documented
* n8n workflows are documented if used
* access setup is clear
* secrets are protected
* README explains setup
* project is ready for CI/CD

---

## Expected Output

At the end of every setup task, provide:

1. Summary of what was created
2. Files changed
3. Commands to run
4. Security notes
5. Next recommended steps
