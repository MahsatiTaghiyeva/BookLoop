 <div align="center">

# 📚 BookLoop

### Buy · Sell · Discover · Exchange Books

**Give books a second life. Keep knowledge moving.**

BookLoop is a student-focused online book marketplace where readers can discover books, browse second-hand listings, save favourites, manage their own listings, and connect with other readers through book exchanges.

[![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.1-000000?logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![SQLAlchemy](https://img.shields.io/badge/ORM-SQLAlchemy-D71F00)](https://www.sqlalchemy.org/)
[![Pytest](https://img.shields.io/badge/Tests-Pytest-0A9EDC?logo=pytest&logoColor=white)](https://pytest.org/)
[![Docker](https://img.shields.io/badge/Container-Docker-2496ED?logo=docker&logoColor=white)](https://www.docker.com/)
[![CI](https://github.com/MahsatiTaghiyeva/BookLoop/actions/workflows/ci.yml/badge.svg)](https://github.com/MahsatiTaghiyeva/BookLoop/actions/workflows/ci.yml)
[![CD](https://github.com/MahsatiTaghiyeva/BookLoop/actions/workflows/cd.yml/badge.svg)](https://github.com/MahsatiTaghiyeva/BookLoop/actions/workflows/cd.yml)

### UE606 — Software Engineering Final Project

**Instructor: Prof. Igor Peretta**

[Live Application](https://bookloop-ey7r.onrender.com/) ·
[GitHub Actions](https://github.com/MahsatiTaghiyeva/BookLoop/actions) ·
[Container Registry](https://github.com/MahsatiTaghiyeva/BookLoop/pkgs/container/bookloop)

[Features](#-features) ·
[Technology](#-technology) ·
[Architecture](#-architecture) ·
[Pipeline](#-cicd-pipeline) ·
[Run Locally](#-getting-started) ·
[Testing](#-testing) ·
[Team](#-team)

</div>

---
---

## 🎥 Project Presentation Video

**Team Members:**
- Mahsati Taghiyeva — Backend Infrastructure
- Narmin Seyidli — Frontend and UI/UX
- Nazrin Zahidova — Marketplace and Integration

**Video:** [Watch Project Presentation](https://drive.google.com/file/d/101kKkELG4ogp47n5UaO9LYfI9l5U58X1/view?usp=sharing)
**Conclusion:**[Watch Conclusion](https://drive.google.com/file/d/1ABU8-ZFQ--an19Nz_IJpMIRSFHlKfJrW/view?t=2.421)


---
## 🌿 About the Project

Buying every required textbook new can be expensive, while many useful books remain unused after their owners finish reading them.

BookLoop was created to make it easier for students and readers to find affordable books and pass pre-owned copies on to someone else.

The platform brings book discovery and a community marketplace together. Users can explore the catalogue, find available copies, publish listings, save interesting books, and arrange exchanges.

The project demonstrates full-stack web development together with modern Software Engineering and DevOps practices.

### Our Mission

- **Make reading more accessible** by helping users find second-hand books.
- **Encourage reuse** and reduce the number of books left unused.
- **Connect readers** through a shared marketplace.
- **Support discovery** with catalogue search and external book-information services.
- **Build responsibly** using modular code, reusable components, database migrations, and automated tests.

---

## 🌐 Live Application

The production application is deployed on Render.

**Live website:** https://bookloop-ey7r.onrender.com/

The application uses Gunicorn as its production WSGI server and supports automated deployment from the main branch.

The first request may take longer when the free Render service is sleeping.

---

## ✨ Features

### 🔐 Accounts and Authentication

- Register an account, log in, and log out.
- Secure password hashing and verification.
- Session management with Flask-Login.
- Form protection with Flask-WTF and CSRF validation.
- Login-protected pages and authorization checks.

### 👤 User Profiles

- View user profiles.
- Edit profile information such as name, biography, and city.
- Restrict profile changes to the authenticated account.

### 📖 Book Catalogue and Discovery

- Browse book information stored in the application database.
- View book details and search catalogue entries.
- Discover external book information through Open Library.
- Use Google Books lookup in the listing workflow.
- Display book covers and fallback images when covers are unavailable.
- Organize books into categories.

### 🛍️ Marketplace

- Browse active user-created listings.
- View listing details and book information.
- Search listings by title, author, and available book information.
- Filter listings by category, condition, type, status, and price.
- Sort listings by date or price.
- Navigate listing results using pagination.
- Create, edit, and manage personal listings.
- Associate images with listings.
- Validate uploaded images and enforce size limits.
- Restrict listing management to authorized owners.

### ❤️ Favourites

- Save listings to a personal favourites collection.
- Remove saved listings.
- View saved items from the favourites page.
- Prevent duplicate favourite records.

### 🔄 Book Exchanges

- Submit exchange requests.
- View sent and received exchange requests.
- Manage exchange requests through the implemented exchange workflow.
- Validate ownership and listing availability.
- Update listing availability according to exchange status.

### 🛒 Shopping Cart

- Add eligible marketplace listings to the shopping cart.
- View selected items and their total price.
- Remove items from the cart.
- Clear the shopping cart.
- Prevent duplicate cart entries.
- Validate listing availability.

The shopping cart is not a complete online payment or checkout system.

### 🔔 Notifications

- Notification models and application components.
- Event-driven notification behavior using Observer-pattern components.
- Notification-related user-interface pages.

### 🛡️ Administration

- Administrator-restricted catalogue management.
- Create and edit book records.
- Manage book categories.
- Validate administrative operations.
- Protect restricted operations from unauthorized users.

> **Feature scope:** The project also defines data models for areas such as purchase requests, messages, reviews, and reports. A database model does not necessarily mean that a complete user-facing workflow is available. The implemented routes and templates are the best reference for the current feature scope.

---

## 🧰 Technology

| Area | Technology |
|---|---|
| Programming language | Python 3.12 |
| Web framework | Flask 3.1 |
| Database access | SQLAlchemy / Flask-SQLAlchemy |
| Development database | SQLite |
| PostgreSQL support | psycopg |
| Schema migrations | Flask-Migrate and Alembic |
| Authentication | Flask-Login |
| Forms and CSRF protection | Flask-WTF and WTForms |
| Frontend | HTML, CSS, JavaScript, Jinja |
| Book discovery | Open Library and Google Books |
| Image hosting | Cloudinary integration (optional configuration) |
| Automated tests | Pytest |
| Production WSGI server | Gunicorn |
| Version control | Git and GitHub |
| Containerization | Docker |
| Continuous Integration | GitHub Actions |
| Continuous Delivery | GitHub Actions |
| Container Registry | GitHub Container Registry |
| Production deployment | Render |
| External monitoring | UptimeRobot |

---

## 🏛️ Architecture

BookLoop uses a modular Flask application structure.

The application factory creates and configures the app, while Flask Blueprints group routes by feature.

```mermaid
flowchart TD
    A["User / Web Browser"] --> B["HTML, CSS, JavaScript and Jinja"]
    B --> C["Flask Routes and Blueprints"]
    C --> D["Forms and Validation"]
    C --> E["Authentication and Authorization"]
    C --> F["Services and Business Logic"]
    F --> G["Repositories and Models"]
    C --> G
    G --> H[("SQLAlchemy Database")]
    F --> I["Open Library API"]
    F --> J["Google Books API"]

    classDef main fill:#C62828,color:#fff,stroke:#A51F1F
    class C,F,G main
```

### Application Layers

- **Routes and Blueprints:** Handle incoming requests and coordinate application behavior.
- **Models:** Define database entities and their relationships.
- **Services:** Contain reusable operations and business logic.
- **Repositories:** Encapsulate selected data-access operations.
- **Forms:** Define and validate user input.
- **Templates:** Render pages using Jinja.
- **Static assets:** Contain CSS, JavaScript, and images.
- **Migrations:** Track database schema changes.
- **Tests:** Verify application behavior and security restrictions.

---

## 🎨 Design Patterns

BookLoop uses several software design patterns and architectural approaches to improve modularity, maintainability, and extensibility.

| Pattern | Implementation | Purpose |
|---|---|---|
| Application Factory | `src/bookloop/__init__.py` | Creates and configures Flask application instances. |
| Repository | `src/bookloop/repositories/` | Encapsulates selected database-access operations. |
| Service Layer | `src/bookloop/services/` | Separates reusable business logic from route handlers. |
| Decorator | Protected application routes | Reuses authentication and authorization behavior. |
| Strategy | `src/bookloop/patterns/sorting.py` | Provides interchangeable listing sorting algorithms. |
| Observer | `src/bookloop/patterns/observer.py` | Separates exchange events from notification behavior. |

### 1. Application Factory Pattern

The `create_app()` function initializes application configuration, extensions, and Flask Blueprints.

This allows application instances to be created for different environments, including development and testing.

### 2. Repository Pattern

Repository components encapsulate selected data-access operations.

This improves separation of concerns and reduces the need to repeat database-access logic.

### 3. Service Layer Pattern

Service components contain reusable application operations.

This keeps route handlers more focused on processing requests and coordinating responses.

### 4. Decorator Pattern

Authentication decorators such as `@login_required` protect restricted routes without repeating authentication logic inside every route function.

### 5. Strategy Pattern

The Strategy Pattern is used for marketplace listing sorting.

```mermaid
flowchart TD
    A["ListingSorter"] --> B["SortingStrategy"]
    B --> C["NewestStrategy"]
    B --> D["OldestStrategy"]
    B --> E["PriceLowStrategy"]
    B --> F["PriceHighStrategy"]
```

Different sorting strategies allow the application to support alternative sorting algorithms through a common interface.

**Benefits:**

- Reduced conditional complexity.
- Improved separation of responsibilities.
- Easier extension with additional sorting strategies.
- Improved testability.

**Source:** `src/bookloop/patterns/sorting.py`

### 6. Observer Pattern

The Observer Pattern is used to separate exchange events from notification behavior.

```mermaid
flowchart TD
    A["Exchange Request Event"] --> B["ExchangeEventPublisher"]
    B --> C["NotificationObserver"]
    C --> D[("Notification Records")]
```

When an exchange event occurs, the publisher notifies registered observers.

This reduces coupling between exchange operations and notification logic.

**Benefits:**

- Event-driven behavior.
- Loose coupling.
- Improved extensibility.
- Separation of business responsibilities.

**Source:** `src/bookloop/patterns/observer.py`

The presence of a pattern-related module should not be interpreted as proof that every possible workflow using that pattern is complete.

---

## 📁 Project Structure

The following is a simplified overview of the main project areas:

```text
BookLoop/
├── .github/
│   └── workflows/
│       ├── ci.yml
│       └── cd.yml
├── migrations/
│   ├── versions/
│   └── ...
├── scripts/
│   └── migrate_sqlite_to_postgres.py
├── src/
│   ├── app.py
│   ├── book_routes.py
│   ├── seed.py
│   ├── book_data.py
│   ├── templates/
│   └── bookloop/
│       ├── __init__.py
│       ├── config.py
│       ├── extensions.py
│       ├── auth/
│       ├── profiles/
│       ├── listings/
│       ├── catalogue/
│       ├── exchanges/
│       ├── cart/
│       ├── notifications/
│       ├── models/
│       ├── repositories/
│       ├── services/
│       ├── patterns/
│       └── static/
├── tests/
├── .gitignore
├── Dockerfile
├── requirements.txt
└── README.md
```

---

## 🔄 CI/CD Pipeline

BookLoop uses an automated development and deployment pipeline to support code quality, containerization, continuous delivery, production deployment, and monitoring.

```mermaid
flowchart TD
    A["Local Development"] --> B["GitHub Feature Branch"]
    B --> C["Commit and Push"]
    C --> D["Pull Request"]
    D --> E["Continuous Integration - GitHub Actions"]
    E --> F["Run Pytest Test Suite"]
    F --> G{"Tests Passed?"}

    G -->|No| H["Fix Code"]
    H --> B

    G -->|Yes| I["Merge to Main"]

    I --> J["Continuous Delivery"]
    J --> K["Build Docker Image"]
    K --> L["Push Image to GHCR"]

    I --> M["Render Auto-Deploy"]
    M --> N["Live BookLoop Application"]
    N --> O["UptimeRobot Monitoring"]

    O -->|Failure Detected| P["Investigate Render Logs"]
    P --> Q["Render Rollback"]
    Q --> N

    classDef main fill:#C62828,color:#fff,stroke:#A51F1F
    classDef success fill:#26734D,color:#fff,stroke:#185C39
    classDef failure fill:#FDE8E8,color:#A51F1F,stroke:#C62828

    class A,B,C,D,E,F,I,J,K,L,M main
    class N,O success
    class H,P,Q failure
```

### Pipeline Workflow

1. Developers implement features on separate Git branches.
2. Changes are committed and pushed to GitHub.
3. Pull requests trigger automated Continuous Integration checks.
4. GitHub Actions installs dependencies and runs the test suite.
5. Failed checks must be investigated and corrected before integration.
6. Successful changes are merged into the main branch.
7. Continuous Delivery builds a Docker image.
8. The Docker image is published to GitHub Container Registry.
9. Render detects changes in the main branch and automatically deploys the application.
10. UptimeRobot monitors production availability.
11. Render logs help investigate production failures.
12. Render rollback can restore a previous successful deployment.

> GHCR image publishing and Render deployment are separate automated processes triggered by changes to the main branch.

---

## 📋 Practical Work Coverage

The project incorporates the technologies introduced throughout the UE606 Software Engineering practical work sessions.

| Practical Work | Topic | BookLoop Implementation |
|---|---|---|
| PW#1 | Git and GitHub | Feature branches, commits, pull requests, and collaboration |
| PW#2 | Web Application | Flask application with static and dynamic routes |
| PW#3 | Unit Testing | Automated Pytest test suite |
| PW#4 | Continuous Integration | GitHub Actions CI workflow |
| PW#5 | Docker | Dockerfile and containerized application |
| PW#6 | Continuous Delivery | Automated Docker image publishing to GHCR |
| PW#7 | Deployment | Render automatic deployment |
| PW#8 | Monitoring and Rollback | UptimeRobot monitoring, Render logs, and rollback procedure |
| Bonus | Design Patterns | Factory, Repository, Service Layer, Decorator, Strategy, and Observer |

---

## 🚀 Getting Started

Follow these instructions to run the project on your computer.

### 1. Prerequisites

Install:

- Python 3.12
- pip
- Git
- Docker (optional for local development)

The following instructions use a local Python environment and SQLite.

### 2. Clone the Repository

```bash
git clone https://github.com/MahsatiTaghiyeva/BookLoop.git
cd BookLoop
```

### 3. Create a Virtual Environment

**Linux / macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows Git Bash:**

```bash
python -m venv .venv
source .venv/Scripts/activate
```

**Windows PowerShell:**

```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 5. Configure Environment Variables

BookLoop reads configuration from environment variables.

For a basic local run, the application can use its development defaults and a local SQLite database.

| Variable | Purpose | Required? |
|---|---|---|
| `SECRET_KEY` | Signs sessions and protects application secrets. | Required in production. |
| `APP_ENV` | Development or production environment. | Optional. |
| `DATABASE_URL` | SQLAlchemy database connection URL. | Optional for local SQLite. |
| `FLASK_DEBUG` | Enables Flask debug mode. | Optional. |
| `SESSION_COOKIE_SECURE` | Controls HTTPS-only session cookies. | Optional. |
| `SEED_DEMO_DATA` | Enables demonstration listings when supported by the seed configuration. | Optional. |
| `CLOUDINARY_CLOUD_NAME` | Cloudinary cloud name. | Optional. |
| `CLOUDINARY_API_KEY` | Cloudinary API key. | Optional. |
| `CLOUDINARY_API_SECRET` | Cloudinary API secret. | Optional. |

Example for Linux, macOS, or Git Bash:

```bash
export SECRET_KEY="replace-with-a-long-random-secret"
export APP_ENV="development"
```

For local SQLite development, leave `DATABASE_URL` unset.

To use PostgreSQL, configure a supported database connection URL:

```bash
export DATABASE_URL="postgresql+psycopg://USERNAME:PASSWORD@HOST:5432/DATABASE_NAME"
```

Never commit real credentials, API secrets, or private environment files to version control.

### 6. Apply Database Migrations

```bash
python -m flask --app src.app db upgrade
```

This creates or updates the database schema using the project's migration history.

### 7. Load Sample Catalogue Data

```bash
python -m src.seed
```

To enable optional demonstration listings:

```bash
SEED_DEMO_DATA=true python -m src.seed
```

Demonstration listings are sample marketplace records intended for testing and presentation purposes.

### 8. Start BookLoop

```bash
python -m flask --app src.app run
```

Open:

```text
http://127.0.0.1:5000
```

Stop the development server with `Ctrl + C`.

---

## 🧪 Testing

BookLoop uses Pytest for automated testing.

The test suite verifies application functionality, validation, authorization, database behavior, and marketplace operations.

### Run All Tests

```bash
python -m pytest -v
```

For a shorter summary:

```bash
python -m pytest -q
```

### Run Specific Test Modules

```bash
python -m pytest tests/test_listings.py -v
```

```bash
python -m pytest tests/test_cart.py -v
```

```bash
python -m pytest tests/test_sorting_strategy.py -v
```

```bash
python -m pytest tests/test_observer_pattern.py -v
```

### Test Coverage Areas

- Application setup and authentication.
- User profiles and access-control decorators.
- Book data and catalogue behavior.
- Marketplace listing operations.
- Search, filtering, sorting, and pagination.
- Listing image validation.
- Favourites and cart behavior.
- Exchange requests.
- Notification components.
- Administrator permissions.
- Database integrity.
- Marketplace security.
- Strategy and Observer patterns.

Test results can change as the project evolves. Run the complete test suite on the current checkout for the latest result.

---

## 🔁 Continuous Integration and Delivery

GitHub Actions workflows are stored in:

```text
.github/workflows/
```

### Continuous Integration — PW#4

**Workflow:** `.github/workflows/ci.yml`

The CI workflow runs on pushes to main and pull requests targeting main.

The workflow:

1. Checks out the repository.
2. Configures Python 3.12.
3. Installs project dependencies.
4. Executes the automated test suite.
5. Reports the workflow result.

Test command:

```bash
python -m pytest -v
```

Continuous Integration helps identify regressions before changes are deployed.

Required status checks should be configured on the main branch to prevent merging changes with failing CI checks.

[View CI Workflow](https://github.com/MahsatiTaghiyeva/BookLoop/actions/workflows/ci.yml)

### Continuous Delivery — PW#6

**Workflow:** `.github/workflows/cd.yml`

The CD workflow builds and publishes the Docker image when changes are pushed to the main branch.

The workflow:

1. Checks out the repository.
2. Authenticates with GitHub Container Registry.
3. Builds the application Docker image.
4. Publishes the image to GHCR.
5. Applies version-identifying image tags.

### Container Image

```text
ghcr.io/mahsatitaghiyeva/bookloop:latest
```

Published image tags include:

- `latest`
- Commit SHA

[View CD Workflow](https://github.com/MahsatiTaghiyeva/BookLoop/actions/workflows/cd.yml)

[View Container Package](https://github.com/MahsatiTaghiyeva/BookLoop/pkgs/container/bookloop)

---

## 🐳 Run with Docker

BookLoop includes a Dockerfile for containerized execution.

### Build the Image

```bash
docker build -t bookloop:latest .
```

### Run the Container

```bash
docker run --rm -p 10000:10000 bookloop:latest
```

To enable demonstration listings:

```bash
docker run --rm -p 10000:10000 -e SEED_DEMO_DATA=true bookloop:latest
```

Open:

```text
http://localhost:10000
```

The container starts the application with Gunicorn and applies database migrations as part of its startup command.

### Run Tests with Docker

```bash
docker run --rm bookloop:latest python -m pytest -q
```

### Pull the Published Image

```bash
docker pull ghcr.io/mahsatitaghiyeva/bookloop:latest
```

```bash
docker run --rm -p 10000:10000 ghcr.io/mahsatitaghiyeva/bookloop:latest
```

If the container package is private, authentication and package access permissions are required.

### Benefits of Docker

- Consistent application environment.
- Simplified dependency management.
- Improved portability.
- Reproducible application builds.
- Easier production deployment.

For persistent deployments, configure a persistent database and persistent image storage.

A container's local filesystem should not be treated as permanent storage.

---

## ☁️ Production Deployment

BookLoop is deployed on Render using the project's Docker configuration.

### Deployment Workflow

1. A feature branch is created.
2. Changes are committed and pushed.
3. A pull request is opened.
4. Automated CI checks run.
5. Successful changes are merged into main.
6. Render detects the updated main branch.
7. Render builds and deploys the updated application.
8. The production application becomes available.

**Production URL:**

https://bookloop-ey7r.onrender.com/

### Production Configuration

Production deployments require appropriate environment configuration, including:

- A secure `SECRET_KEY`.
- An appropriate `APP_ENV`.
- Database configuration.
- HTTPS-compatible session settings.
- Optional external image-storage credentials.

Production credentials must not be stored in the repository.

---

## 📊 Monitoring and Rollback

### UptimeRobot Monitoring — PW#8

BookLoop uses UptimeRobot to monitor the availability of its production application.

External HTTP monitoring helps detect application outages and availability problems.

### Render Logs

Render provides application logs that can be used to investigate:

- Application startup errors.
- Database connection problems.
- HTTP errors.
- Deployment failures.
- Runtime exceptions.

### Failure Recovery Procedure

If a production failure occurs:

1. Identify the availability problem.
2. Review UptimeRobot monitoring information.
3. Investigate the application logs in Render.
4. Identify the affected deployment.
5. Select a previous successful deployment.
6. Perform a rollback in Render.
7. Verify that the production website is working again.
8. Correct or revert the faulty source-code change.
9. Restore automatic deployment when appropriate.

```mermaid
flowchart LR
    A["Production Failure"] --> B["UptimeRobot Alert"]
    B --> C["Investigate Render Logs"]
    C --> D["Rollback"]
    D --> E["Verify Recovery"]
    E --> F["Fix Source Code"]

    classDef failure fill:#C62828,color:#fff,stroke:#A51F1F
    classDef success fill:#26734D,color:#fff,stroke:#185C39

    class A,B failure
    class E,F success
```

Monitoring and rollback help reduce downtime and improve application reliability.

A rollback procedure is considered verified only after it has been successfully demonstrated.

---

## 🗃️ Database Migrations

BookLoop uses Flask-Migrate and Alembic to manage schema changes.

### Useful Commands

```bash
# Show the current database revision
python -m flask --app src.app db current

# Show available migration heads
python -m flask --app src.app db heads

# Apply migrations
python -m flask --app src.app db upgrade

# Check whether model changes need a migration
python -m flask --app src.app db check
```

When changing database models, create and review a migration before applying it to an existing database.

### Database Initialization

The seed module provides initial book and category records.

Optional demonstration listings can be used to populate the marketplace for testing and presentation.

### Database Persistence

SQLite is suitable for local development.

Production deployments should use persistent database storage to avoid losing application data when containers are replaced or restarted.

PostgreSQL support is available in the project configuration. Actual production persistence depends on the deployed database configuration.

---

## 🔐 Security Notes

- Passwords are handled using secure password hashing rather than plaintext storage.
- Forms use CSRF protection through Flask-WTF.
- Authentication protects restricted operations.
- Authorization checks restrict listing and profile management.
- Administrative operations require appropriate permissions.
- Listing image uploads have application-level validation and size limits.
- Production deployments must provide a strong `SECRET_KEY`.
- Database credentials and third-party API secrets must remain outside source control.
- HTTPS and secure session cookies should be used in production.

Security-sensitive changes should be tested against authenticated and unauthenticated users.

---

## 🎬 Final Project Video Presentation

**Course:** UE606 — Software Engineering

**Instructor:** Prof. Igor Peretta

**Project:** BookLoop

**Video presentation:** TBD — final video link

**Live application:** https://bookloop-ey7r.onrender.com/

**Video presentation:** https://drive.google.com/file/d/101kKkELG4ogp47n5UaO9LYfI9l5U58X1/view?usp=sharing

### Video Timestamp Table

| Timestamp | Segment | Practical Work |
|---|---|---|
| TBD | Introduction and pipeline overview | Overview |
| TBD | GitHub repository tour | PW#1, PW#2 |
| TBD | Local application demonstration | PW#2 |
| TBD | Docker build and run | PW#5 |
| TBD | Automated testing and intentional test failure | PW#3 |
| TBD | Design patterns | Bonus |
| TBD | Pull request and Continuous Integration | PW#4 |
| TBD | Continuous Delivery and GHCR | PW#6 |
| TBD | Render automatic deployment | PW#7 |
| TBD | Monitoring, failure, and rollback | PW#8 |
| TBD | Conclusion and team contributions | Wrap-up |

**Conclusion (Lessons learned):** https://drive.google.com/file/d/1ABU8-ZFQ--an19Nz_IJpMIRSFHlKfJrW/view?t=2.421

The final presentation demonstrates the application, development workflow, automated tests, containerization, deployment pipeline, and production monitoring.

The commit-to-production and failure-recovery segments must be recorded as continuous takes.

---

## 👥 Team

BookLoop is a collaborative university Software Engineering project developed by a team of three students.

The team uses Git and GitHub to coordinate development, integrate changes, and maintain a shared codebase.

### Team Members

| Member | GitHub | Role |
|---|---|---|
| Member 1 | [MahsatiTaghiyeva](https://github.com/MahsatiTaghiyeva) | Backend and Infrastructure |
| Member 2 | [seyidlinermin3-creator](https://github.com/seyidlinermin3-creator) | Frontend Development |
| Member 3 | [nazrinzahidova](https://github.com/nazrinzahidova) | Marketplace Development and Integration |

### Contribution Table

| Member | Main Contributions |
|---|---|
| Member 1 | Backend infrastructure, database architecture, database models, migrations, authentication, user management, application configuration, and deployment infrastructure. |
| Member 2 | Frontend development, page layouts, visual interface, navigation, templates, styling, and user experience. |
| Member 3 | Database-driven book catalogue, listing CRUD, listing image management, search, filtering, sorting, pagination, favourites, shopping cart, exchange requests, administrator catalogue management, validation, authorization, automated tests, Strategy and Observer patterns, frontend-backend integration, CI/CD contributions, monitoring setup, database seeding, and project documentation. |

### Team Collaboration

- Feature-based Git branches.
- Meaningful commit messages.
- Pull requests.
- Integration into the main branch.
- Automated testing.
- Shared project documentation.
- Collaborative debugging and deployment.

---

## 🧭 Future Improvements

BookLoop is an evolving university project.

Potential next steps include:

- Completing and expanding purchase-request workflows.
- Developing user-to-user messaging.
- Completing reviews and ratings.
- Expanding reporting and moderation tools.
- Extending notification workflows.
- Improving external book-information integration.
- Adding more browser-level and end-to-end tests.
- Improving persistent database and image-storage configuration.
- Expanding production monitoring and recovery verification.
- Improving application performance and accessibility.

These are development directions, not claims that the features are already complete.

---

## 📚 Lessons Learned

Throughout the development of BookLoop, the team gained practical experience in:

- Full-stack web application development.
- Modular software architecture.
- Relational database design.
- Authentication and authorization.
- Git and GitHub collaboration.
- Automated software testing.
- Software design patterns.
- Docker containerization.
- Continuous Integration.
- Continuous Delivery.
- Automated production deployment.
- Application monitoring.
- Production failure investigation and recovery.

The project demonstrates how Software Engineering principles and DevOps practices can be combined to develop and maintain a real web application.

---

<div align="center">

## 💚 One book. More than one story.

A book's journey does not have to end when its first reader turns the last page.

**Discover it. Share it. Pass it on.**

Made with ☕ and a love for books.

**BookLoop — UE606 Software Engineering Final Project**

</div>
