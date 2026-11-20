# 📚 BookLoop
### Buy, Sell & Exchange Books

BookLoop is a university book exchange platform that allows students to discover, buy, sell, and exchange academic books.

The project aims to create a simple and accessible environment where students can give their previously owned books a second life while finding affordable learning materials.

---

## 🎯 Project Objectives

- Discover academic books from different categories.
- Buy books listed by other students.
- Sell previously owned books.
- Exchange books with other readers.
- Search for books by title or other relevant information.
- View detailed information about individual books.
- Save favorite books.
- Communicate with other users.

---

## 🛠️ Technologies

The project is developed using technologies covered throughout the Software Engineering course.

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| HTML5 | Webpage structure |
| CSS3 | Styling and responsive design |
| JavaScript | Frontend interactivity |
| Jinja2 | Dynamic HTML rendering |
| SQLAlchemy | Database interaction (planned) |
| SQLite / PostgreSQL | Data storage (planned) |
| Pytest | Automated testing (planned) |
| Git & GitHub | Version control and collaboration |
| GitHub Actions | CI/CD automation (planned) |
| Docker | Application containerization (planned) |
| GitHub Container Registry | Container image storage (planned) |
| Render | Application deployment (planned) |

---

## 📁 Project Structure

The following structure represents the project after completing PW2.

```text
BookLoop/
│
├── .gitignore
├── requirements.txt
├── README.md
│
└── src/
    │
    ├── __init__.py
    ├── app.py
    ├── book_data.py
    ├── book_routes.py
    │
    ├── templates/
    │   └── index.html
    │
    └── bookloop/
        └── static/
            └── css/
                └── style.css
```

### File Responsibilities

| File | Description |
|---|---|
| `.gitignore` | Excludes virtual environments, cache files and sensitive information from Git. |
| `requirements.txt` | Contains the Python dependencies required by the project. |
| `src/__init__.py` | Makes the `src` directory a Python package. |
| `src/app.py` | Creates the Flask application and registers the main routes. |
| `src/book_data.py` | Contains temporary sample book data. |
| `src/book_routes.py` | Implements book browsing, searching and book-detail routes. |
| `src/templates/index.html` | Contains the BookLoop homepage using HTML and Jinja2. |
| `src/bookloop/static/css/style.css` | Contains the homepage styling and responsive design. |

---

## ⚙️ Implemented Features – PW2

PW2 focuses on establishing the Python and Flask foundation of BookLoop.

The following functionality is introduced:

### 1. Flask Application
- Initial Flask application setup.
- Homepage route (`/`).
- Dynamic greeting route (`/greet/<name>`).
- Integration of HTML templates with Flask.

### 2. Homepage and Frontend
- Navigation bar.
- Hero section introducing BookLoop.
- Search bar.
- Browse Books button.
- Featured books section.
- Book categories.
- Footer.
- Responsive styling using CSS.

### 3. Book Browsing and Searching
- Display available books (`/books`).
- Search books using query parameters (`/books?q=python`).
- View individual book details (`/books/<book_id>`).
- Store temporary sample book information using Python lists or dictionaries.

**Note:** Book information is currently stored in Python data structures. Database integration will be introduced in a later project phase.

---

## 🚀 Installation and Setup

Follow these steps to run BookLoop locally.

### 1. Clone the repository

```bash
git clone <repository-url>
```

### 2. Navigate to the project directory

```bash
cd BookLoop
```

### 3. Create a virtual environment

```bash
python3 -m venv .venv
```

### 4. Activate the virtual environment

On Linux / macOS:

```bash
source .venv/bin/activate
```

On Windows:

```bash
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Flask application

```bash
python -m src.app
```

### 7. Open the application

Open your browser and navigate to:

```text
http://127.0.0.1:5000
```

---

## 🧪 Available Routes

After completing PW2, the following routes are introduced:

| HTTP Method | Route | Description |
|---|---|---|
| GET | `/` | Displays the BookLoop homepage. |
| GET | `/greet/<name>` | Displays a personalized greeting. |
| GET | `/books` | Displays available books. |
| GET | `/books?q=python` | Searches for books. |
| GET | `/books/<book_id>` | Displays details of a particular book. |

---

## 👥 Development Team

BookLoop is developed collaboratively by a team of three students as part of the UE606 Software Engineering course.

The project follows a collaborative Git and GitHub workflow, with responsibilities divided among team members.

---

## 📌 Development Progress

| Project Work | Main Objective | Status |
|---|---|---|
| PW1 | Project initialization and GitHub setup | Completed |
| PW2 | Python, Flask foundation, homepage and sample book routes | Completed |
| PW3 | Modular Flask architecture and backend organization | Planned |
| PW4 | Database integration and data persistence | Planned |
| PW5–PW8 | Further application development, testing, deployment and CI/CD | Planned |

*The exact implementation of subsequent project works will follow the course requirements.*

---

## 🔮 Future Improvements

Planned functionality includes:

- User registration and authentication.
- Database integration using SQLAlchemy.
- Book listing management.
- Buying and exchanging books.
- Favorites and user profiles.
- Messaging between users.
- Automated testing with Pytest.
- Docker containerization.
- GitHub Actions workflows.
- Deployment to Render.

---

## 🎓 Academic Context

This project is developed as part of the **UE606 – Software Engineering** course.

The objective is to apply software engineering principles and technologies progressively, from initial application development to testing, containerization and deployment.
