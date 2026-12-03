
<div align="center">

# 📚 BookLoop

### ♻️ Buy · Sell · Exchange Books

**Give books a second life. Make knowledge easier to access.**

A university-focused book marketplace where students and readers can discover books, publish listings, save favorites, and arrange exchanges.

<br>

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.1-000000?logo=flask&logoColor=white)
![SQLite](https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite&logoColor=white)
![Pytest](https://img.shields.io/badge/Tests-184%20passed-brightgreen?logo=pytest&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/CI-GitHub%20Actions-2088FF?logo=githubactions&logoColor=white)
![Docker](https://img.shields.io/badge/Container-Docker-2496ED?logo=docker&logoColor=white)
![GHCR](https://img.shields.io/badge/CD-GHCR-24292F?logo=github)
![Render](https://img.shields.io/badge/Hosting-Render-46E3B7?logo=render)
![Monitoring](https://img.shields.io/badge/Monitoring-UptimeRobot-3BD671)

**[🌐 Live BookLoop](https://bookloop-ey7r.onrender.com/)**

<br>

[✨ Features](#-features) · [🛠️ Tech Stack](#️-tech-stack) · [🚀 Getting Started](#-getting-started) · [🧪 Testing](#-testing) · [🗺️ Roadmap](#️-roadmap)

</div>

---

## 🌱 About BookLoop

BookLoop is a web-based marketplace created to help students find affordable books and give pre-owned books a second life.

Users can explore a book catalogue, publish and manage listings, save books to their favorites, and send exchange requests. The project is built with **Python and Flask**, following a modular architecture and applying software engineering principles throughout development.

### 🎯 Our Goals

- 📖 Make academic and other books easier to discover.
- 💸 Help students access learning materials at more affordable prices.
- ♻️ Encourage reuse by giving pre-owned books a second life.
- 🤝 Connect readers who want to exchange books.
- 🧩 Apply clean architecture, reusable components, and design patterns.
- 🧪 Improve reliability through automated testing and continuous integration.

---

## ✨ Features

### 🔐 Authentication & Account Security

- User registration, login, and logout.
- Secure password hashing and verification.
- Duplicate-email validation.
- Session management with Flask-Login.
- CSRF protection with Flask-WTF.
- Protected routes and reusable administrator access-control decorators.

### 👤 User Profiles

- View user profiles.
- Edit profile information, including name, biography, and city.
- Restrict profile updates to the authenticated account.

### 📚 Book Catalogue

- Browse books using database-backed data.
- View book details.
- Search the catalogue.
- Display helpful empty states when no books are available or no search results match.

### 🏷️ Marketplace Listings

- Browse user-created listings.
- View listing details.
- Search, filter, and sort listings where supported by the current routes.
- Create, edit, and manage listings.
- Associate images with listings, subject to the application's upload validation and configured limits.

### ❤️ Favorites

- Add listings to favorites.
- Remove listings from favorites.
- View saved listings.
- Display an empty state when no favorites have been saved.

### 🔄 Book Exchanges

- Submit exchange requests.
- View exchange-related information through the available routes.
- Accept exchange requests using a conditional database update intended to reserve both listings together and reduce conflicts from simultaneous acceptance attempts.

> **ℹ️ Project scope note:** The database also contains models for purchase requests, messages, notifications, reviews, and reports. A model being present does not automatically mean its complete user-facing workflow is finished. See [🚧 Roadmap](#️-roadmap).

---

## 🛠️ Tech Stack

| Category | Technologies |
|---|---|
| Language | Python 3.12 |
| Backend | Flask 3.1 |
| ORM & Database | SQLAlchemy, Flask-SQLAlchemy, SQLite |
| Migrations | Flask-Migrate, Alembic |
| Authentication | Flask-Login |
| Forms & Security | Flask-WTF, WTForms |
| Frontend | HTML5, CSS3, JavaScript |
| Testing | Pytest |
| Version Control | Git, GitHub |
| Continuous Integration | GitHub Actions |
| Containerization | Docker |
| Continuous Delivery | GitHub Actions, GitHub Container Registry (GHCR) |
| Cloud Hosting | Render |
| Monitoring | Render Logs, UptimeRobot |

### 🔭 Possible Future Technologies

These are potential additions, not requirements for running the current development version:

- 🐘 PostgreSQL — possible production database.
- 🐳 Docker Compose — multi-container development or deployment.

---

## 🏗️ Architecture & Project Structure

BookLoop follows a modular Flask structure. Application setup, feature modules, database models, services, templates, static assets, migrations, and tests are kept in separate areas.

### 🧱 Main Architecture Concepts

- **Application Factory:** `create_app()` creates and configures the Flask application.
- **Blueprints:** Feature-specific modules organize routes and related functionality.
- **Models:** SQLAlchemy models represent application data and relationships.
- **Repositories:** Encapsulate data-access operations where applicable.
- **Services:** Keep reusable business logic separate from route handlers.
- **Templates:** Jinja templates render data provided by the application.
- **Static Assets:** CSS and JavaScript support the user interface and client-side interactions.

### 📂 High-Level Folder Structure

```text
BookLoop/
├── .github/
│   └── workflows/
│       ├── ci.yml
│       └── cd.yml
├── migrations/
│   ├── versions/
│   └── ...
├── src/
│   ├── app.py
│   └── bookloop/
│       ├── __init__.py
│       ├── config.py
│       ├── extensions.py
│       ├── auth/
│       ├── profiles/
│       ├── books/
│       ├── listings/
│       ├── exchanges/
│       ├── models/
│       ├── repositories/
│       ├── services/
│       └── static/
│           ├── css/
│           └── js/
├── src/templates/
│   ├── auth/
│   ├── books/
│   ├── exchanges/
│   ├── listings/
│   ├── profiles/
│   └── ...
├── tests/
│   ├── conftest.py
│   └── test_*.py
├── Dockerfile
├── .dockerignore
├── requirements.txt
└── README.md
```

> 📝 **Note:** This is a high-level overview. The exact folder tree may vary between branches and should be checked against the current repository.

---

## 🧠 Design Patterns

The project uses design patterns to improve separation of responsibilities, reusability, and maintainability.

| Pattern | Project Example | Purpose | Status |
|---|---|---|---|
| 🏭 Factory | `create_app()` | Creates and configures the Flask application | Implemented |
| 🗂️ Repository | `UserRepository` | Encapsulates data-access operations | Implemented |
| ⚙️ Service Layer | `AuthService`, `ProfileService` | Separates business logic from route handlers | Implemented |
| 🛡️ Decorator | Authentication and `admin_required` decorators | Reuses access-control logic | Implemented |
| 👀 Observer | Event-driven notification handling | Allows components to react to events | Planned / to verify |
| 🔀 Strategy | Interchangeable sorting strategies | Encapsulates alternative algorithms | Planned / to verify |

The Observer and Strategy patterns should only be described as implemented once their concrete implementations are present and integrated into the application.

---

## 🗄️ Database

BookLoop uses **SQLAlchemy** as its Object Relational Mapper (ORM) and **SQLite** as its current development database. **Flask-Migrate** and **Alembic** are used to manage schema changes.

### Main Data Entities

| Entity | Purpose |
|---|---|
| `users` | User accounts and profile information |
| `categories` | Book categories |
| `books` | Book catalogue information |
| `listings` | Books offered by users |
| `listing_images` | Images associated with listings |
| `favorites` | Listings saved by users |
| `purchase_requests` | Purchase-request data model |
| `exchange_requests` | Exchange requests between users |
| `messages` | Message data model |
| `notifications` | Notification data model |
| `reviews` | Review data model |
| `reports` | Reported content or activity |

### 🔒 Database Integrity

The database design uses integrity mechanisms such as:

- Primary and foreign keys.
- Unique and check constraints.
- Indexes.
- SQLite foreign-key enforcement.

### 🔧 Database Migration Commands

Check the current migration:

```bash
python -m flask --app src.app db current
```

View migration heads:

```bash
python -m flask --app src.app db heads
```

Apply migrations:

```bash
python -m flask --app src.app db upgrade
```

Check whether model changes require a migration:

```bash
python -m flask --app src.app db check
```

---

## 🚀 Getting Started

Follow these steps to run BookLoop locally.

### ✅ Prerequisites

Make sure you have installed:

- Python 3.12
- Git
- pip
- (Optional) Docker, if you want to run the containerized version

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/MahsatiTaghiyeva/BookLoop.git
cd BookLoop
```

### 2️⃣ Create a Virtual Environment

```bash
python3 -m venv .venv
```

### 3️⃣ Activate the Environment

**Linux / macOS:**

```bash
source .venv/bin/activate
```

**Windows (PowerShell):**

```powershell
.venv\Scripts\Activate.ps1
```

### 4️⃣ Install Dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 5️⃣ Configure Environment Variables

Set the configuration values required by your local setup. If the application expects a Flask secret key from the environment, configure it using the variable name expected by the current project configuration.

🔐 **Important:** Never commit secret keys, passwords, production credentials, or private configuration files to GitHub.

### 6️⃣ Apply Database Migrations

```bash
python -m flask --app src.app db upgrade
```

### 7️⃣ Start the Application

```bash
python -m src.app
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

> 💡 If port `5000` is already in use, stop the process using it or configure the application to use another available port.

---

## 🧪 Testing

BookLoop uses **Pytest** to check application behavior, including application setup, authentication, book browsing, profiles, listings, favorites, exchanges, and other covered components.

### ▶️ Run the Test Suite

Activate your virtual environment, then run:

```bash
python -m pytest -v
```

### 🏆 Latest Reported Test Result

<div align="center">

# ✅ 184 passed

**Latest test result reported by the development team**

</div>

This result reflects the reported local test run. Test results may change as the code evolves, so run the command above on the current checkout to verify the latest state.

🧭 Automated tests are important, but they do not replace manual browser testing. Forms, buttons, navigation, visual behavior, and complete user journeys should also be checked in the running application.

---

## ⚙️ Continuous Integration

BookLoop uses **GitHub Actions** to automate testing when changes are pushed or pull requests are opened against the configured branch.

Workflow location:

```text
.github/workflows/ci.yml
```

### Typical CI Steps

1. 📥 Check out the repository.
2. 🐍 Set up the required Python version.
3. 📦 Install dependencies from `requirements.txt`.
4. 🧪 Run the Pytest suite.

To run the test command locally:

```bash
python -m pytest -v
```

To inspect CI results, open the repository on GitHub, select the **Actions** tab, and choose the relevant workflow run.

---

## 🐳 Docker

BookLoop includes a Dockerfile for building and running a container image.

### Build the Image

```bash
docker build -t bookloop:latest .
```

### Check the Image

```bash
docker image ls
```

### Run the Container

```bash
docker run --rm -p 5000:5000 bookloop:latest
```

Then visit:

```text
http://localhost:5000
```

To check running containers:

```bash
docker ps
```

Stop the container with `Ctrl + C` in the terminal where it is running.

> 🚀 **Production note:** The simple Docker command is intended for local testing. A production deployment should use an appropriate WSGI server, environment-based secrets, persistent storage for uploaded files, and a production database where appropriate.

---

## 📦 Continuous Delivery (PW6)

The `.github/workflows/cd.yml` workflow builds the Docker image on pushes to `main` and publishes it to GitHub Container Registry (GHCR) using GitHub Actions and `GITHUB_TOKEN`.

Container package: [BookLoop on GHCR](https://github.com/MahsatiTaghiyeva/BookLoop/pkgs/container/bookloop).

Image tags:

- `ghcr.io/mahsatitaghiyeva/bookloop:latest`
- `ghcr.io/mahsatitaghiyeva/bookloop:<commit-sha>`

Private packages require authorized registry access. Verify image publication in GitHub Actions and Packages.

---

## ☁️ Automated Cloud Deployment (PW7)

**Live application:** [BookLoop on Render](https://bookloop-ey7r.onrender.com/)

Render is connected to the GitHub repository and builds the application from its Dockerfile rather than pulling the GHCR image.

| Setting | Configuration |
|---|---|
| Branch | `main` |
| Environment | Docker |
| Auto-Deploy | On Commit / Yes (intended configuration) |

The deployment pipeline is:

1. Create a feature branch and open a pull request.
2. Wait for CI tests to pass before merging into `main`.
3. GitHub Actions builds and publishes a new image to GHCR.
4. Render independently builds and deploys the new commit.
5. Verify the deployment status and the public application URL.

The homepage title was updated as a deployment verification change. Confirm the corresponding successful Render event and public page before marking the automation test complete.

---

## 📡 Monitoring & Rollback (PW8)

### Internal Monitoring — Render Logs

Open the BookLoop service in Render and select **Logs** to inspect application output, errors, and runtime behavior.

### External Monitoring — UptimeRobot

| Setting | Configuration |
|---|---|
| Monitor type | HTTP(S) |
| URL | https://bookloop-ey7r.onrender.com/ |
| Interval | 5 minutes |
| Email alerts | Configure and verify the alert contact |

The monitor has been created. Verify that its status becomes **Up** and that email notifications are enabled. Free hosting may introduce cold-start delays.

### Rollback & Recovery

1. Coordinate with the Render service owner before changing the live deployment.
2. Open **Events** and select a known stable previous deployment.
3. Select **Rollback** and confirm the operation.
4. Verify the rolled-back application is Live and accessible.
5. Restore the latest known stable version after the exercise.
6. Re-enable **Auto-Deploy** in Settings and verify the live application again.

Rollback changes the deployed version, not the GitHub commit history. It is not a database backup or restore procedure.

**Verification status:** Monitor creation is confirmed; Render Logs, successful monitoring checks, email alerts, rollback and Auto-Deploy restoration require confirmation from the team.

---

## 🗺️ Roadmap

BookLoop is being developed incrementally. The following areas are planned or require further implementation and verification.

- [ ] 🛒 Complete the purchase-request workflow.
- [ ] 💬 Implement user-to-user messaging.
- [ ] ⭐ Complete reviews and ratings.
- [ ] 🚩 Implement reporting and moderation workflows.
- [ ] 🔔 Complete notifications and event-driven delivery.
- [ ] 🛡️ Expand administrator catalogue and moderation workflows.
- [ ] 👀 Complete and verify the Observer pattern implementation.
- [ ] 🔀 Complete and verify the Strategy pattern implementation.
- [ ] 🧪 Expand integration and browser-level testing.
- [ ] 🔐 Review upload handling, authorization, and production security settings.
- [x] ☁️ Configure cloud deployment on Render.
- [ ] Verify rollback, recovery, and persistent file storage.
- [ ] 🐘 Evaluate PostgreSQL and Docker Compose if needed.

The scope of completed features should always reflect the code in the active branch—not simply the presence of a database model.

---

## 👥 Development Team

BookLoop is developed by a team of three students.

| Team Member | Main Responsibilities |
|---|---|
| Member 1 | Database design, models, authentication, user profiles, and Render deployment |
| Member 2 | Frontend development, templates, styling, and user interface |
| Member 3 | Books, categories, listings, search, favorites, exchange functionality, and external monitoring |

The team collaborates through Git and GitHub. Feature branches and pull requests can be used to review changes before merging them into the main branch.

---

## 📌 Project Status

BookLoop is a university Web Programming and Software Engineering project under active development.

### ✅ Working Areas

- Flask application setup and application factory.
- Modular configuration and extension initialization.
- Database models and migration infrastructure.
- User authentication and session management.
- User profile management.
- Repository and service-layer components.
- Authentication and authorization decorators.
- SQLite foreign-key enforcement.
- Database-backed book browsing and favorites.
- Listing and exchange functionality covered by the current implementation.
- Automated tests, with a latest reported result of **184 passing tests**.
- GitHub Actions CI workflow.
- Dockerfile and local containerization workflow.
- Continuous Delivery workflow and GHCR image publication (PW6).
- Render-hosted application and automatic deployment configuration (PW7).
- UptimeRobot HTTP monitor configured (PW8); successful checks and alert delivery remain to be verified.

### 🔜 Main Priorities

- Manually verify frontend interactions and complete user journeys.
- Finish the remaining marketplace workflows.
- Expand automated and browser-level testing.
- Review security and production configuration.
- Verify monitoring alerts, rollback, and restoration of automatic deployment.

---

<div align="center">

## 💚 The Idea Behind BookLoop

**A book can finish its journey with one reader and begin a new one with another.**

Let's make sharing knowledge easier—one book at a time. 📚

<br>

Made with ☕, teamwork, and a love for books.

</div>
