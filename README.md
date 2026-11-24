# 📚 BookLoop
### Buy, Sell & Exchange Books

BookLoop is a book marketplace that allows people to discover, buy, sell, and exchange books.

The platform aims to create a simple and accessible environment where readers can give previously owned books a second life while finding affordable books.

---

## 🎯 Project Objectives

- Discover books from different categories.
- Buy books listed by other users.
- Sell previously owned books.
- Exchange books with other readers.
- Search for books by title, author, or other relevant information.
- View detailed information about individual books.
- Save favorite books.
- Communicate with other users.

---

## 🛠️ Technologies

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| HTML5 | Webpage structure |
| CSS3 | Styling and responsive design |
| JavaScript | Frontend interactivity |
| Jinja2 | Dynamic HTML rendering |
| Flask-SQLAlchemy | Database integration |
| SQLAlchemy | ORM and database operations |
| SQLite | Local development database |
| PostgreSQL | Planned production database |
| Flask-Migrate / Alembic | Database schema migrations |
| Pytest | Automated testing |
| Git & GitHub | Version control and collaboration |
| GitHub Actions | Planned CI automation |
| Docker | Planned application containerization |
| GitHub Container Registry | Planned container image storage |
| Render | Planned application deployment |

---

## 📁 Project Structure

```text
BookLoop/
├── .gitignore
├── README.md
├── requirements.txt
├── migrations/
│   ├── alembic.ini
│   ├── env.py
│   ├── script.py.mako
│   └── versions/
├── tests/
│   ├── conftest.py
│   ├── test_app.py
│   └── test_books.py
└── src/
    ├── __init__.py
    ├── app.py
    ├── book_data.py
    ├── book_routes.py
    └── bookloop/
        ├── __init__.py
        ├── config.py
        ├── extensions.py
        ├── models/
        │   ├── __init__.py
        │   ├── user.py
        │   ├── category.py
        │   ├── book.py
        │   ├── listing.py
        │   ├── listing_image.py
        │   ├── purchase_request.py
        │   ├── exchange_request.py
        │   ├── favorite.py
        │   ├── message.py
        │   ├── review.py
        │   ├── notification.py
        │   └── report.py
        ├── static/
        │   └── css/
        └── templates/
```

---

## 🏗️ Implemented Architecture

BookLoop now uses the Flask application factory pattern.

- `src/bookloop/__init__.py` creates and configures the Flask application.
- `src/bookloop/config.py` contains application configuration.
- `src/bookloop/extensions.py` initializes shared Flask extensions.
- `src/app.py` provides the application entry point.
- Blueprints organize application routes.
- SQLAlchemy models represent the database entities.

The database is configured to use SQLite during local development. The configuration supports an environment-provided `DATABASE_URL` for other database systems.

---

## 🗄️ Database Design

The initial database schema contains 12 application tables:

1. Users
2. Categories
3. Books
4. Listings
5. Listing Images
6. Purchase Requests
7. Exchange Requests
8. Favorites
9. Messages
10. Reviews
11. Notifications
12. Reports

Database relationships and integrity constraints are defined through SQLAlchemy models.

Flask-Migrate and Alembic manage database schema changes.

The initial migration has been generated and applied successfully.

To apply future migrations:

```bash
flask --app src.app db upgrade
```

To generate a migration after model changes:

```bash
flask --app src.app db migrate -m "Describe your changes"
```

---

## ⚙️ Implemented Features

### Flask Application

- Application factory architecture.
- Homepage route (`/`).
- Dynamic greeting route (`/greet/<name>`).
- HTML templates rendered using Jinja2.

### Book Browsing

- Display available books (`/books`).
- Search books using query parameters.
- Search by title and author.
- View individual book details (`/books/<book_id>`).
- Return HTTP 404 for nonexistent books.

**Note:** Book browsing currently uses temporary sample data. Database-backed marketplace functionality remains under development.

---

## 🧪 Automated Testing

Pytest is configured with shared fixtures.

Tests use an isolated in-memory SQLite database, keeping the development database separate.

Run all tests:

```bash
python -m pytest -v
```

Current test coverage includes:

- Application initialization.
- Homepage response.
- Greeting route.
- Unknown route handling.
- Book catalogue.
- Book searching.
- Book detail pages.
- Invalid book IDs.

**Current result: 12 tests passed.**

Database model tests are still in progress.

---

## 🚀 Installation and Setup

### 1. Clone the repository

```bash
git clone <repository-url>
cd BookLoop
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

### 3. Activate it

Linux / macOS:

```bash
source .venv/bin/activate
```

Windows:

```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Apply database migrations

```bash
flask --app src.app db upgrade
```

### 6. Run the application

```bash
python -m src.app
```

Open:

```text
http://127.0.0.1:5000
```

---

## 👥 Development Team

BookLoop is developed collaboratively by a team of three students as part of the UE606 Software Engineering course.

The project follows a collaborative Git and GitHub workflow.

---

## 📌 Development Progress

| Project Work | Main Objective | Status |
|---|---|---|
| PW1 | Git and GitHub fundamentals | Completed |
| PW2 | Python and Flask foundation | Completed |
| PW3 | Application architecture, database models, migrations and initial tests | In progress |
| PW4 | GitHub Actions CI | Not started |