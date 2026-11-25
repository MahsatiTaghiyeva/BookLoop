# 📚 BookLoop
### Buy, Sell & Exchange Books

BookLoop is a book marketplace that allows people to discover, buy, sell, and exchange books.

The platform aims to create a simple and accessible environment where readers can give previously owned books a second life while finding affordable books.

---

## Table of Contents

- [Project Objectives](#project-objectives)
- [Technologies](#technologies)
- [Project Structure](#project-structure)
- [Application Architecture](#application-architecture)
- [Design Patterns](#design-patterns)
- [Database](#database)
- [Implemented Features](#implemented-features)
- [Testing](#testing)
- [Installation and Setup](#installation-and-setup)
- [Running the Application](#running-the-application)
- [Development Team](#development-team)
- [Project Progress](#project-progress)

---

## Project Objectives

The main objectives of BookLoop are to:

- Provide a platform for students to discover academic books.
- Allow users to create accounts and manage their profiles.
- Support buying, selling, and exchanging used books.
- Organize books into categories.
- Encourage book reuse and make academic materials more accessible.
- Apply software engineering principles and design patterns.
- Develop a maintainable application using a structured architecture.

---

## Technologies

### Currently Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Flask | Web application framework |
| Flask-SQLAlchemy | Database integration and ORM |
| SQLAlchemy | Database operations |
| SQLite | Development database |
| Flask-Migrate | Database schema migrations |
| Alembic | Migration management |
| Flask-Login | User authentication and session management |
| Flask-WTF | Forms and CSRF protection |
| WTForms | Form validation |
| HTML5 | Page structure |
| CSS3 | Styling and responsive layout |
| JavaScript | Client-side functionality |
| Pytest | Automated testing |
| Git and GitHub | Version control and collaboration |

### Planned Technologies

The following technologies are planned for later development stages:

- PostgreSQL
- Docker and Docker Compose
- GitHub Actions
- GitHub Container Registry (GHCR)
- Render deployment

---

## Project Structure

The application follows a modular structure that separates authentication, profiles, models, repositories, services, routes, templates, and tests.

```text
BookLoop/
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
│   ├── bookloop/
│   │   ├── __init__.py
│   │   ├── config.py
│   │   ├── extensions.py
│   │   │
│   │   ├── auth/
│   │   │   ├── __init__.py
│   │   │   ├── decorators.py
│   │   │   ├── forms.py
│   │   │   └── routes.py
│   │   │
│   │   ├── profiles/
│   │   │   ├── __init__.py
│   │   │   ├── forms.py
│   │   │   └── routes.py
│   │   │
│   │   ├── models/
│   │   │   ├── __init__.py
│   │   │   ├── user.py
│   │   │   ├── book.py
│   │   │   ├── category.py
│   │   │   ├── listing.py
│   │   │   ├── listing_image.py
│   │   │   ├── favorite.py
│   │   │   ├── purchase_request.py
│   │   │   ├── exchange_request.py
│   │   │   ├── message.py
│   │   │   ├── notification.py
│   │   │   ├── review.py
│   │   │   └── report.py
│   │   │
│   │   ├── repositories/
│   │   │   ├── __init__.py
│   │   │   └── user_repository.py
│   │   │
│   │   ├── services/
│   │   │   ├── __init__.py
│   │   │   ├── auth_service.py
│   │   │   └── profile_service.py
│   │   │
│   │   └── static/
│   │       └── css/
│   │           └── style.css
│   │
│   └── templates/
│       ├── index.html
│       ├── auth/
│       │   ├── login.html
│       │   └── register.html
│       ├── books/
│       │   ├── explore.html
│       │   └── detail.html
│       └── profiles/
│           ├── view.html
│           └── edit.html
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
│   └── test_profiles.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Application Architecture

BookLoop uses a modular Flask architecture with an application factory and separate layers for handling requests and business logic.

### Application Factory

The `create_app()` function in `src/bookloop/__init__.py` creates and configures the Flask application.

It is responsible for:

- Loading application configuration.
- Initializing extensions.
- Registering application blueprints.
- Importing models.
- Configuring authentication.

This approach makes the application easier to test, configure, and extend.

### Blueprints

The application uses Flask Blueprints to organize functionality into separate modules.

Current modules include:

- Authentication
- User profiles
- Book-related routes

### Repository Layer

Repositories handle database access and separate database operations from business logic.

For example, `UserRepository` provides methods to retrieve and save user records.

### Service Layer

Services contain application business logic.

Current services include:

- `AuthService` – registration and authentication logic.
- `ProfileService` – retrieving and updating user profiles.

Routes communicate with services instead of directly implementing database operations.

---

## Design Patterns

The project incorporates design patterns to improve maintainability, reusability, and separation of responsibilities.

The course requires the implementation of six design patterns.

| Design Pattern | Purpose | Current Status |
|---|---|---|
| Factory | Creates and configures the Flask application using `create_app()` | Implemented |
| Repository | Separates database operations from business logic | Implemented |
| Service Layer | Organizes application business logic into services | Implemented |
| Decorator | Provides reusable access control for protected routes | Implemented |
| Observer | Supports event-driven notifications | Planned |
| Strategy | Allows different marketplace sorting strategies | Planned |

The remaining patterns will be integrated into the application as their corresponding features are developed.

---

## Database

BookLoop uses SQLAlchemy as its ORM and SQLite as the current development database.

The database schema is managed using Flask-Migrate and Alembic.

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

- Primary keys
- Foreign keys
- Unique constraints
- Check constraints
- Indexes
- SQLite foreign-key enforcement

Foreign-key enforcement is enabled for SQLite connections through SQLAlchemy's connection event system.

### Database Migrations

To check the current migration:

```bash
python -m flask --app src.app db current
```

To view available migration heads:

```bash
python -m flask --app src.app db heads
```

To apply migrations:

```bash
python -m flask --app src.app db upgrade
```

To check whether model changes require a migration:

```bash
python -m flask --app src.app db check
```

---

## Implemented Features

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

**Development note:** The database models for marketplace functionality are present, but the complete database-backed buying, selling, and exchange workflows are still under development.

---

## Testing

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

### Running Tests

Activate the virtual environment and run:

```bash
python -m pytest -v
```

**Latest recorded test result: 56 passed.**

Tests are continuously expanded as new functionality is implemented.

---

## Installation and Setup

### 1. Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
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

Open the application in your browser at:

```text
http://127.0.0.1:5000
```

---

## Development Team

BookLoop is developed by a team of three students.

| Team Member | Main Responsibilities |
|---|---|
| Member 1 | Database design, models, authentication, and user profiles |
| Member 2 | Books, categories, listings, search, favorites, and exchange functionality |
| Member 3 | Frontend development, templates, styling, and user interface |

Team members collaborate through Git and GitHub using feature branches and pull requests.

---

## Project Progress

The project is being developed incrementally throughout the Web Programming course.

### Completed Work

- Flask application setup.
- Application factory and configuration.
- Database models and initial migration.
- User authentication and session management.
- User profile management.
- Repository and Service Layer implementation.
- Admin authorization decorator.
- SQLite foreign-key enforcement.
- Automated tests for implemented functionality.

### Planned Work

- Complete database-backed marketplace functionality.
- Listing creation and management.
- Favorites and exchange workflows.
- Event-driven notifications using the Observer pattern.
- Marketplace sorting using the Strategy pattern.
- Additional frontend integration.
- Expanded automated testing.
- Docker containerization.
- GitHub Actions CI pipeline.
- GHCR image publishing.
- Deployment.

---

## Project Goal

BookLoop aims to provide a practical and user-friendly university book exchange platform while demonstrating the application of modern web development technologies, software architecture principles, database management, testing, and design patterns.