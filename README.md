# 📚 BookLoop
### Buy, Sell & Exchange Books

BookLoop is a university book marketplace that allows students and readers to discover, buy, sell, and exchange books.

The platform aims to create a simple and accessible environment where readers can give previously owned books a second life while finding affordable academic materials.

Built with Python, Flask, SQLAlchemy, and modern web technologies, BookLoop demonstrates practical software engineering principles, modular application architecture, database management, automated testing, continuous integration, and containerization.

---

## 📑 Table of Contents

- [Project Objectives](#project-objectives)
- [Technologies](#technologies)
- [Project Structure](#project-structure)
- [Application Architecture](#application-architecture)
- [Design Patterns](#design-patterns)
- [Database](#database)
- [Implemented Features](#implemented-features)
- [Testing](#testing)
- [Continuous Integration](#continuous-integration)
- [Docker Containerization](#docker-containerization)
- [Installation and Setup](#installation-and-setup)
- [Running the Application](#running-the-application)
- [Development Team](#development-team)
- [Project Progress](#project-progress)

---

## 🎯 Project Objectives

The main objectives of BookLoop are to:

- Provide a platform for students to discover academic books.
- Allow users to create accounts and manage their profiles.
- Support buying, selling, and exchanging used books.
- Organize books into categories.
- Encourage book reuse and make academic materials more accessible.
- Apply software engineering principles and design patterns.
- Develop a maintainable application using a structured architecture.
- Apply automated testing and continuous integration.
- Containerize the application to improve portability and deployment.

---

## 🛠️ Technologies

### Currently Used

| Technology | Purpose |
|---|---|
| Python 3.12 | Main programming language |
| Flask 3.1 | Web application framework |
| Flask-SQLAlchemy | Database integration and ORM |
| SQLAlchemy | Database operations |
| SQLite | Development database |
| Flask-Migrate | Database schema migrations |
| Alembic | Migration management |
| Flask-Login | Authentication and session management |
| Flask-WTF | Forms and CSRF protection |
| WTForms | Form validation |
| HTML5 | Page structure |
| CSS3 | Styling and responsive layout |
| JavaScript | Client-side functionality |
| Pytest | Automated testing |
| Git | Version control |
| GitHub | Repository hosting and collaboration |
| GitHub Actions | Continuous integration |
| Docker | Application containerization |

### Planned Technologies

The following technologies are planned for subsequent development stages:

- PostgreSQL – production database.
- Docker Compose – multi-container application management, if required.
- GitHub Container Registry (GHCR) – Docker image publishing.
- Render – application deployment.

---

## 📁 Project Structure

BookLoop follows a modular project structure that separates authentication, profiles, models, repositories, services, routes, templates, static files, and automated tests.

```text
BookLoop/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── migrations/
│   ├── versions/
│   ├── alembic.ini
│   └── ...
│
├── src/
│   ├── app.py
│   ├── book_data.py
│   ├── book_routes.py
│   │
│   └── bookloop/
│       ├── __init__.py
│       ├── config.py
│       ├── extensions.py
│       │
│       ├── auth/
│       │   ├── __init__.py
│       │   ├── decorators.py
│       │   ├── forms.py
│       │   └── routes.py
│       │
│       ├── profiles/
│       │   ├── __init__.py
│       │   ├── forms.py
│       │   └── routes.py
│       │
│       ├── models/
│       │   ├── __init__.py
│       │   ├── user.py
│       │   ├── book.py
│       │   ├── category.py
│       │   ├── listing.py
│       │   ├── listing_image.py
│       │   ├── favorite.py
│       │   ├── purchase_request.py
│       │   ├── exchange_request.py
│       │   ├── message.py
│       │   ├── notification.py
│       │   ├── review.py
│       │   └── report.py
│       │
│       ├── repositories/
│       │   ├── __init__.py
│       │   └── user_repository.py
│       │
│       ├── services/
│       │   ├── __init__.py
│       │   ├── auth_service.py
│       │   └── profile_service.py
│       │
│       └── static/
│           └── css/
│               └── style.css
│
├── templates/
│   ├── index.html
│   ├── auth/
│   │   ├── login.html
│   │   └── register.html
│   ├── books/
│   │   ├── explore.html
│   │   └── detail.html
│   └── profiles/
│       ├── view.html
│       └── edit.html
│
├── tests/
│   ├── conftest.py
│   ├── test_app.py
│   ├── test_auth.py
│   ├── test_auth_login.py
│   ├── test_auth_service.py
│   ├── test_book_data.py
│   ├── test_books.py
│   ├── test_database_integrity.py
│   ├── test_decorators.py
│   └── ...
│
├── Dockerfile
├── .dockerignore
├── .gitignore
├── requirements.txt
└── README.md
```

*Note: The structure above highlights the main application components. Additional modules and test files may exist as development continues.*

---

## 🏗️ Application Architecture

BookLoop uses a modular Flask architecture with an application factory and separate layers for handling requests, database operations, and business logic.

### Application Factory

The `create_app()` function in `src/bookloop/__init__.py` creates and configures the Flask application.

It is responsible for:

- Loading application configuration.
- Initializing Flask extensions.
- Registering application blueprints.
- Importing application models.
- Configuring authentication.

The application factory makes the project easier to test, configure, and extend.

### Blueprints

Flask Blueprints organize functionality into separate modules.

Current modules include:

- Authentication.
- User profiles.
- Book-related functionality.

### Repository Layer

Repositories handle database access and separate database operations from business logic.

For example, `UserRepository` provides methods for retrieving and saving user records.

### Service Layer

Services contain application business logic.

Current services include:

- `AuthService` – registration and authentication logic.
- `ProfileService` – retrieving and updating user profiles.

Routes communicate with services rather than implementing all database operations directly.

---

## 🧩 Design Patterns

BookLoop incorporates software design patterns to improve maintainability, reusability, and separation of responsibilities.

The course requires six design patterns.

| Design Pattern | Implementation | Purpose | Status |
|---|---|---|---|
| Factory | `create_app()` | Creates and configures the Flask application | Implemented |
| Repository | `UserRepository` | Separates database operations from business logic | Implemented |
| Service Layer | `AuthService`, `ProfileService` | Organizes application business logic | Implemented |
| Decorator | `admin_required` and authentication decorators | Provides reusable access control | Implemented |
| Observer | Planned event-driven notification system | Allows components to react to application events | Planned |
| Strategy | Planned marketplace sorting strategies | Supports interchangeable sorting algorithms | Planned |

The remaining patterns will be integrated as their corresponding application features are developed.

---

## 🗄️ Database

BookLoop uses SQLAlchemy as its Object Relational Mapper (ORM) and SQLite as its current development database.

Database schema changes are managed through Flask-Migrate and Alembic.

### Database Tables

The initial database schema contains 12 tables:

| Table | Purpose |
|---|---|
| `users` | Stores user accounts and profile information |
| `categories` | Stores book categories |
| `books` | Stores book information |
| `listings` | Represents books offered by users |
| `listing_images` | Stores images associated with listings |
| `favorites` | Stores users' favorite listings |
| `purchase_requests` | Stores purchase requests |
| `exchange_requests` | Stores exchange requests |
| `messages` | Stores communication between users |
| `notifications` | Stores user notifications |
| `reviews` | Stores user reviews |
| `reports` | Stores reported content or activity |

### Database Integrity

The database uses:

- Primary keys.
- Foreign keys.
- Unique constraints.
- Check constraints.
- Indexes.
- SQLite foreign-key enforcement.

Foreign-key enforcement is enabled for SQLite connections through SQLAlchemy's connection event system.

### Database Migrations

Check the current migration:

```bash
python -m flask --app src.app db current
```

View available migration heads:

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

## ✨ Implemented Features

The following features are currently implemented:

### Application Setup

- Flask application factory.
- Modular application configuration.
- Flask extension initialization.
- Blueprint registration.

### Authentication

- User registration.
- User login.
- User logout.
- Password hashing and verification.
- Duplicate email validation.
- Session management using Flask-Login.
- CSRF protection using Flask-WTF.

### User Profiles

- View user profiles.
- Edit profile information.
- Update name, biography, city, and profile image.
- Restrict profile editing to the authenticated user.

### Authorization

- Reusable `admin_required` decorator.
- Login requirement for protected routes.
- Administrator-only access control.
- HTTP 403 response for authenticated users without administrator privileges.

### Book Browsing

- Book exploration page.
- Book detail page.
- Book search functionality.
- Temporary sample book data for development.

### Development Note

The database models for marketplace functionality are present, but complete database-backed buying, selling, and exchange workflows are still under development.

---

## 🧪 Testing

BookLoop uses Pytest for automated testing.

The test suite covers:

- Application creation and routes.
- User registration and authentication.
- Authentication service logic.
- Book browsing and search.
- User profile management.
- Authorization decorators.
- Database integrity.
- SQLite foreign-key enforcement.
- Marketplace-related functionality.

### Running Tests

Activate the virtual environment and execute:

```bash
python -m pytest -v
```

**Latest recorded test result: 56 passed.**

The test suite is continuously expanded as new functionality is implemented.

---

## ⚙️ Continuous Integration

BookLoop uses GitHub Actions to automate testing whenever changes are pushed to the main branch or a pull request targets the main branch.

The CI workflow is defined in:

```text
.github/workflows/ci.yml
```

### CI Workflow

The workflow performs the following operations:

1. Checks out the repository.
2. Sets up Python 3.12.
3. Installs project dependencies.
4. Runs the automated Pytest suite.

### Workflow Triggers

| Event | Trigger |
|---|---|
| Push | Changes pushed to `main` |
| Pull Request | Pull requests targeting `main` |

### Running CI Locally

The same test command used by the CI pipeline can be executed locally:

```bash
python -m pytest -v
```

### Viewing CI Results

To inspect workflow executions:

1. Open the BookLoop GitHub repository.
2. Navigate to the **Actions** tab.
3. Select the **BookLoop CI** workflow.
4. Inspect the execution results.

A successful workflow indicates that the automated test job completed without errors.

---

## 🐳 Docker Containerization

BookLoop is containerized using Docker to make the application portable and easier to run in different environments.

Docker packages the application, its Python runtime, and its dependencies into an image.

### Dockerfile

The project contains a root-level `Dockerfile`:

```dockerfile
# Official Python base image
FROM python:3.12-slim

# Set working directory
WORKDIR /app

# Copy dependencies
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application source code
COPY . .

# Expose Flask port
EXPOSE 5000

# Start BookLoop
CMD ["python", "-m", "src.app"]
```

### Dockerfile Instructions

| Instruction | Purpose |
|---|---|
| `FROM` | Defines the Python base image |
| `WORKDIR` | Sets the working directory inside the container |
| `COPY` | Copies application files into the image |
| `RUN` | Installs Python dependencies |
| `EXPOSE` | Documents the application port |
| `CMD` | Defines the application startup command |

The project also contains a `.dockerignore` file to exclude unnecessary files, including the local virtual environment, Git metadata, and Python cache files.

### Building the Docker Image

From the project root directory, execute:

```bash
docker build -t bookloop:latest .
```

This command builds a Docker image named `bookloop` with the `latest` tag.

### Verifying the Image

List locally available Docker images:

```bash
docker image ls
```

### Running the Docker Container

Start the BookLoop application inside a container:

```bash
docker run --rm -p 5000:5000 bookloop:latest
```

The `-p` option maps port 5000 on the host machine to port 5000 inside the container.

The `--rm` option automatically removes the container after it stops.

### Accessing BookLoop

Once the container starts, open:

```text
http://localhost:5000
```

The BookLoop homepage should be accessible through your browser.

### Verifying the Running Container

Open another terminal and execute:

```bash
docker ps
```

This command displays active containers, including the BookLoop container.

### Stopping the Container

Press:

```text
Ctrl + C
```

in the terminal running BookLoop.

Because the container was started with `--rm`, Docker automatically removes it after it stops.

### Docker Implementation Status

- [x] Dockerfile created.
- [x] Python 3.12 base image configured.
- [x] Application dependencies installed inside the image.
- [x] Application source code copied into the image.
- [x] Port 5000 exposed.
- [x] Docker image successfully built.
- [x] Docker container successfully started.
- [x] BookLoop homepage accessed through `localhost:5000`.
- [x] Running container verified using `docker ps`.

---

## 🚀 Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/MahsatiTaghiyeva/BookLoop.git
cd BookLoop
```

Replace `<YOUR_GITHUB_REPOSITORY_URL>` with the actual GitHub repository URL.

### 2. Create a Virtual Environment

```bash
python3 -m venv .venv
```

### 3. Activate the Virtual Environment

On Linux:

```bash
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Apply Database Migrations

```bash
python -m flask --app src.app db upgrade
```

### 6. Run the Application

```bash
python -m src.app
```

Open the application in your browser:

```text
http://127.0.0.1:5000
```

---

## 👥 Development Team

BookLoop is developed by a team of three students.

| Team Member | Main Responsibilities |
|---|---|
| Member 1 | Database design, models, authentication, and user profiles |
| Member 2 | Books, categories, listings, search, favorites, and exchange functionality |
| Member 3 | Frontend development, templates, styling, and user interface |

Team members collaborate through Git and GitHub using feature branches and pull requests.

---

## 📈 Project Progress

BookLoop is being developed incrementally throughout the Web Programming and Software Engineering course.

### Completed Work

- Flask application setup.
- Application factory and configuration.
- Database models and initial migration.
- User authentication and session management.
- User profile management.
- Repository pattern implementation.
- Service Layer implementation.
- Decorator pattern implementation.
- SQLite foreign-key enforcement.
- Automated tests for implemented functionality.
- GitHub Actions CI workflow.
- Dockerfile configuration.
- Docker image creation and verification.
- Running BookLoop inside a Docker container.
- Accessing the containerized application through the browser.

### Upcoming Development

- Complete database-backed marketplace functionality.
- Listing creation and management.
- Favorites and exchange workflows.
- Event-driven notifications using the Observer pattern.
- Marketplace sorting using the Strategy pattern.
- Additional frontend integration.
- Expanded automated testing.
- Docker Compose, if required for multi-container development.
- GitHub Container Registry (GHCR) image publishing.
- Deployment and monitoring.

---

## 🎯 Project Goal

BookLoop aims to provide a practical and user-friendly university book exchange platform while demonstrating the application of modern web development technologies, software architecture principles, database management, automated testing, continuous integration, and containerization.

The project emphasizes maintainable code, collaborative development, and practical implementation of software engineering concepts.