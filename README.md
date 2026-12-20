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

[Features](#-features) · [Technology](#-technology) · [Run Locally](#-getting-started) · [Testing](#-testing) · [Project Structure](#-project-structure)

</div>

---

## 🌿 About the Project

Buying every required textbook new can be expensive, while many useful books remain unused after their owners finish reading them. BookLoop was created to make it easier for students and readers to find affordable books and pass pre-owned copies on to someone else.

The platform brings book discovery and a community marketplace together. Users can explore the catalogue, find available copies, publish listings, save interesting books, and arrange exchanges.

### Our mission

- **Make reading more accessible** by helping users find second-hand books.
- **Encourage reuse** and reduce the number of books left unused.
- **Connect readers** through a shared marketplace.
- **Support discovery** with catalogue search and external book-information services.
- **Build responsibly** using modular code, reusable components, database migrations, and automated tests.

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
- Browse book information stored in the application's database.
- View book details and search catalogue entries.
- Discover external book information through Open Library.
- Use Google Books lookup in the listing workflow to help identify a book.
- Display fallback cover images when a cover is unavailable.

### 🛍️ Marketplace
- Browse active user-created listings.
- View listing details and book information.
- Search, filter, and sort listings using the available marketplace controls.
- Create, edit, and manage personal listings.
- Associate images with listings, with upload validation and size limits.

### ❤️ Favourites
- Save listings to a personal favourites collection.
- Remove saved listings.
- View saved items from the favourites page.

### 🔄 Book Exchanges
- Submit exchange requests.
- View exchange-related information.
- Accept exchange requests through the implemented exchange workflow.

### 🛒 Cart and 🔔 Notifications
- BookLoop includes cart and notification modules and corresponding user-interface pages.
- Available actions depend on the current implementation and account state.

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
| Book discovery | Open Library and Google Books integrations |
| Image hosting | Cloudinary integration (optional configuration) |
| Automated tests | Pytest |
| Production WSGI server | Gunicorn |
| Containerization | Docker |
| CI/CD | GitHub Actions and GitHub Container Registry |

---

## 🏛️ Architecture

BookLoop uses a modular Flask application structure. The application factory creates and configures the app, while Flask Blueprints group routes by feature.

The codebase separates several responsibilities:

- **Routes and Blueprints** handle incoming requests and coordinate application behavior.
- **Models** define database entities and their relationships.
- **Services** contain reusable operations and business logic.
- **Repositories** provide a place to encapsulate data-access operations.
- **Forms** define and validate user input.
- **Templates** render pages using Jinja.
- **Static assets** contain the CSS, JavaScript, and images used by the interface.
- **Migrations** track database schema changes.

### Design principles and patterns

The codebase includes examples of these approaches:

| Pattern / principle | Example | Why it is useful |
|---|---|---|
| Application Factory | `create_app()` | Creates the Flask app with centralized configuration. |
| Blueprint-based modularity | `auth`, `profiles`, `listings`, `catalogue` | Keeps feature routes organised. |
| Repository | `UserRepository` | Encapsulates selected data-access operations. |
| Service Layer | Authentication and profile services | Keeps reusable logic outside route handlers. |
| Decorators | Authentication and administrator checks | Reuses access-control behavior. |
| Strategy | Listing sorting components | Supports alternative sorting approaches. |
| Observer | Observer-pattern components | Provides a structure for reacting to events. |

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
│       └── patterns/
├── tests/
├── Dockerfile
├── requirements.txt
└── README.md
```

---

## 🚀 Getting Started

Follow these instructions to run the project on your computer.

### 1. Prerequisites

Install:

- Python 3.12
- `pip`
- Git

Docker is optional. The instructions below use a local Python environment and SQLite.

### 2. Clone the repository

```bash
git clone https://github.com/MahsatiTaghiyeva/BookLoop.git
cd BookLoop
```

### 3. Create a virtual environment

**Linux / macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows PowerShell:**

```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 5. Configure environment variables

BookLoop reads configuration from environment variables. For a basic local run, the application can use its development defaults and a local SQLite database.

For a custom configuration, set the following variables before starting the application:

| Variable | Purpose | Required? |
|---|---|---|
| `SECRET_KEY` | Signs sessions and protects application secrets. | Required in production; set a private value for deployment. |
| `APP_ENV` | Application environment, such as `development` or `production`. | Optional; defaults to `development`. |
| `DATABASE_URL` | SQLAlchemy database connection URL. | Optional; defaults to SQLite. |
| `FLASK_DEBUG` | Enables Flask debug mode when explicitly set to a truthy value. | Optional; defaults to off. |
| `SESSION_COOKIE_SECURE` | Controls whether session cookies require HTTPS. | Optional; defaults based on `APP_ENV`. |
| `CLOUDINARY_CLOUD_NAME` | Cloudinary cloud name for hosted listing images. | Optional. |
| `CLOUDINARY_API_KEY` | Cloudinary API key. | Optional. |
| `CLOUDINARY_API_SECRET` | Cloudinary API secret. | Optional. |

Example for Linux / macOS:

```bash
export SECRET_KEY="replace-with-a-long-random-secret"
export APP_ENV="development"
```

For local SQLite development, you can leave `DATABASE_URL` unset.

To use PostgreSQL, set `DATABASE_URL` to a PostgreSQL connection URL supported by SQLAlchemy, for example:

```bash
export DATABASE_URL="postgresql://USERNAME:PASSWORD@HOST:5432/DATABASE_NAME"
```

Do not commit real credentials, API secrets, or private `.env` files to version control. In production, BookLoop refuses to start if `SECRET_KEY` is missing.

### 6. Apply database migrations

From the project root, run:

```bash
python -m flask --app src.app db upgrade
```

This creates or updates the database schema using the project's migration history.

### 7. (Optional) Load sample catalogue data

If you want to populate the local catalogue with the project's sample data, run:

```bash
python -m src.seed
```

### 8. Start BookLoop

```bash
python -m src.app
```

Open the application in your browser:

```text
http://127.0.0.1:5000
```

Stop the development server with `Ctrl + C`.

---

## 🧪 Testing

BookLoop uses Pytest for automated testing.

Run the full test suite from the project root:

```bash
python -m pytest -v
```

For a shorter summary:

```bash
python -m pytest -q
```

The test suite includes coverage for areas such as:

- Application setup and authentication.
- User profiles and access-control decorators.
- Book data and catalogue behavior.
- Marketplace listings, search, and sorting.
- Listing images and image-service behavior.
- Favourites and cart behavior.
- Exchange requests.
- Notifications.
- Database integrity and marketplace security.

Test results can change as the project evolves. Run the commands above on your current checkout for the latest result.

---

## 🔁 Continuous Integration and Delivery

GitHub Actions workflows are stored in:

```text
.github/workflows/
```

### Continuous Integration

The `ci.yml` workflow runs on pushes to `main` and pull requests targeting `main`. It checks out the project, configures Python 3.12, installs dependencies, and runs:

```bash
python -m pytest -v
```

### Container image publishing

The `cd.yml` workflow builds the Docker image and publishes it to GitHub Container Registry when changes are pushed to `main`. It publishes a `latest` tag and a tag based on the commit SHA.

You can view workflow runs from the **Actions** tab of the GitHub repository.

---

## 🐳 Run with Docker

A Dockerfile is included in the repository.

### Build the image

```bash
docker build -t bookloop:latest .
```

### Run the container

```bash
docker run --rm -p 10000:10000 bookloop:latest
```

Then open:

```text
http://localhost:10000
```

The container starts the application with Gunicorn and applies database migrations as part of its startup command.

For persistent deployments, configure a persistent database and persistent image storage. A container's local filesystem should not be treated as permanent storage.

---

## 🗃️ Database Migrations

BookLoop uses Flask-Migrate and Alembic to manage schema changes.

Useful commands:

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

---

## 🔐 Security Notes

- Passwords are handled using password hashing rather than storing plaintext passwords.
- Forms use CSRF protection through Flask-WTF.
- Authentication and authorization checks protect restricted operations.
- Listing image uploads have application-level validation and size limits.
- Production deployments must provide a strong `SECRET_KEY`.
- Keep database credentials and third-party API secrets outside source control.
- Use HTTPS in production and configure secure cookies accordingly.

Security-sensitive changes should be tested against both authenticated and unauthenticated users.

---

## 🧭 Future Improvements

BookLoop is an evolving university project. Potential next steps include:

- Completing and expanding purchase-request workflows.
- Developing user-to-user messaging.
- Completing reviews and ratings.
- Expanding reporting and moderation tools.
- Extending notification workflows and event-driven behavior.
- Adding more integration and browser-level tests.
- Improving deployment, monitoring, and persistent file storage.

These are development directions, not claims that the features are already complete.

---

## 👥 Team

BookLoop is a collaborative university software engineering project developed by a team of three students.

The project brings together backend development, database design, marketplace functionality, frontend implementation, testing, and integration. The team uses Git and GitHub to coordinate changes and maintain the codebase.

---

<div align="center">

## 💚 One book. More than one story.

A book's journey does not have to end when its first reader turns the last page.

**Discover it. Share it. Pass it on.**

Made with ☕ and a love for books.

</div>
