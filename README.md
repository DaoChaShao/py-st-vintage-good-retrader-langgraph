<p align="right">
  Language Switch / 语言选择：
  <a href="./README.zh-CN.md">🇨🇳 中文</a> | <a href="./README.md">🇬🇧 English</a>
</p>

**INTRODUCTION**
---

**Vintage Goods** is a full-stack web application designed to streamline vintage and second-hand goods trading, covering
inventory management, purchasing, resale, restocking, customer management, and profit tracking.

The application provides a centralised platform for managing the entire trading lifecycle, from product acquisition and
inventory registration to resale and financial record management. It is particularly designed to support cross-border
trading involving multiple currencies, exchange rates, and shipping costs.

Built with Python, Streamlit, FastAPI, and SQLAlchemy, the project adopts a decoupled frontend and backend architecture
with asynchronous database access and RESTful API communication. It supports both local SQLite and cloud-based
PostgreSQL databases, providing flexibility for local development and cloud deployment.

**FEATURES**
---

- **Inventory Management** — Manage product records, SKU validation, keyword search, product categorisation, and stock
  status filtering.
- **Purchase and Resale Management** — Manage purchasing, resale, and restocking workflows throughout the product
  lifecycle.
- **Financial Tracking** — Track acquisition costs, transaction prices, additional expenses, exchange rates, shipping
  fees, and expected profits.
- **Customer Management** — Maintain customer information, including names, gender, and geographical locations, to
  support cross-border trading records.
- **User Management** — Support user registration, authentication, password hashing, JWT issuance, account management,
  and role-based page access control.
- **Database Management** — Support asynchronous CRUD operations, database initialisation, and data migration from
  SQLite to PostgreSQL.
- **Performance Optimisation** — Optimise data loading and user interactions through Streamlit Session State and
  caching.
- **Data Validation** — Ensure structured API communication through Pydantic models, type constraints, and request and
  response schemas.

**TECHNICAL ARCHITECTURE**
---

The project follows a modular, three-tier architecture that separates the presentation, application, and data layers to
improve maintainability, scalability, and extensibility.

| Layer                         | Technologies                        |
|-------------------------------|-------------------------------------|
| Programming Language          | Python 3.12                         |
| Frontend                      | Streamlit                           |
| Backend                       | FastAPI, Uvicorn                    |
| API Communication             | RESTful APIs, HTTPS, Requests       |
| Data Validation               | Pydantic                            |
| Database ORM                  | SQLAlchemy                          |
| Database                      | SQLite, PostgreSQL                  |
| Asynchronous Database Drivers | aiosqlite, asyncpg                  |
| Authentication                | JWT, Argon2                         |
| Configuration Management      | YAML, PyYAML                        |
| Dependency Management         | uv                                  |
| Code Quality                  | Ruff                                |
| Version Control               | Git, GitHub                         |
| Changelog Management          | Conventional Commits, git-changelog |

**CLOUD DEPLOYMENT**
---

The application has been deployed using a distributed cloud architecture, with the frontend, backend, and database
independently hosted on dedicated cloud platforms.

| Component   | Cloud Platform            |
|-------------|---------------------------|
| Frontend    | Streamlit Community Cloud |
| Backend     | Render                    |
| Database    | Supabase PostgreSQL       |
| Source Code | GitHub                    |

**DEPLOYMENT DETAILS**
---
The deployed frontend communicates with the FastAPI backend through HTTPS-based RESTful APIs, while the backend
interacts with the PostgreSQL database through an asynchronous SQLAlchemy data access layer.

Database credentials are managed separately from the source code using Render Secret Files. The deployment supports
remote access, persistent cloud-based data storage, and independent frontend and backend updates from a shared GitHub
repository.

**PRIVACY NOTICE**
---

This application is designed to process the data you provide to generate customized suggestions and results. Your
privacy is paramount.

**We do not collect, store, or transmit your personal information or data.** All processing occurs locally on your
device (in your browser or runtime environment), and **no data is ever sent to an external server or third party.**

- **Local Processing:** Your data never leaves your device. The entire analysis and generation process happens locally.
- **No Data Retention:** Since no data is transmitted, none is stored on any server. Closing the application typically
  clears any temporary local data.
- **Transparency:** The entire codebase is open source. You are encouraged to review the [code](./) to verify how your
  data is handled.

In summary, you maintain full control and ownership of your data at all times.

**LICENCE**
---
This project is open source and available under the **[BSD-3-Clause Licence](LICENCE)**.

In simple terms, this is a very permissive licence that allows you to freely use this code for almost any purpose,
including in proprietary projects, as long as you include the original copyright and licence notice.

Feel free to fork, modify, and build upon this work! We simply ask that you give credit where credit is due.

**ENVIRONMENT SETUP**
---
This project uses **Python 3.12** and [uv](https://docs.astral.sh/uv/) for fast dependency management and virtual
environment handling. The required Python version is automatically detected from the [.python-version](.python-version)
file.

1. **Installing uv**:  
   If you don't have `uv` installed, you can install it using the following command:
    ```bash
    curl -LsSf https://astral.sh/uv/install.sh | sh
    # This installation method works on macOS and Linux.
    ```
   Alternatively, you can install it by running the following PowerShell command:
    ```bash
    powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
    # This installation method works on Windows.
    ```

   **💡 Recommended**: For the best experience, install `uv` as a standalone tool. Avoid installing it within `pip` or
   `conda` environments to prevent potential dependency conflicts.

2. **Adding Dependencies**:

- To add a main (production) dependency:
    ```bash
    uv add <package_name>
    # This automatically updates pyproject.toml and installs the package
    ```
- To add a development dependency:
    ```bash
    uv add <package_name> --group dev
    # Example: uv add ruff --group dev
    # This adds the package to the [project.optional-dependencies.dev] section automatically
    ```
- To add other types of optional dependencies (e.g., test, docs):
    ```bash
    uv add <package_name> --group test
    uv add <package_name> --group docs
    ```
- To import dependencies from a `requirements.txt` file:
    ```bash
    uv add -r requirements.txt
    # This reads packages from requirements.txt and adds them to pyproject.toml
    ```

3. Removing Dependencies

- To remove a main (production) dependency:
    ```bash
    uv remove <package_name>
    # This automatically updates pyproject.toml and removes the package
    ```
- To remove a development dependency:
    ```bash
    uv remove <package_name> --group dev
    # Example: uv remove ruff --group dev
    # This removes the package from the [project.optional-dependencies.dev] section
    ```
- To remove other types of optional dependencies:
    ```bash
    uv remove <package_name> --group test
    uv remove <package_name> --group docs
    ```

4. **Managing the Environment**

- After using add/remove commands, sync the environment:
    ```bash
    uv sync
    ```

**CHANGELOG**
---
This project uses [git-changelog](https://github.com/pawamoy/git-changelog) to automatically generate and maintain a
changelog based on [Conventional Commits](https://www.conventionalcommits.org/).

1. **Installation**
   ```bash
   pip install git-changelog
   # or use uv to add it as a development dependency
   uv add git-changelog --group dev
   ```
2. **Verify Installation**
   ```bash
   pip show git-changelog
   # or check the version specifically
   pip show git-changelog | grep Version
   ```
3. **Configuration**
   Ensure you have a properly configured `pyproject.toml` file at the project root. The configuration should specify
   Conventional Commits as the changelog style. Here is an example configuration:
   ```toml
   [tool.git-changelog]
   version = "0.1.0"
   style = "conventional-commits"
   output = "CHANGELOG.md"
   ```
4. **Generate Changelog**
   ```bash
   git-changelog --output CHANGELOG.md
   # Or use uv to run it if installed as a dev dependency
   uv run git-changelog --output CHANGELOG.md
   ```
   This command creates or updates the `CHANGELOG.md` file with all changes based on your git history.
5. **Push Changes**
   ```bash
   git push origin main
   ```
   Alternatively, use your IDE's Git interface (e.g., `Git → Push` in many editors).
6. **Note**:

- The changelog is automatically generated from your commit messages following the Conventional Commits specification.
- Run the generation command whenever you want to update the changelog, typically before a release or after significant
  changes.
