"""Reader-facing catalogue categories in the order shown on the homepage."""

READER_CATEGORIES = (
    ("Personal Development", "growth"),
    ("Psychology", "mind"),
    ("Classics", "quill"),
    ("Fantasy", "castle"),
    ("Mystery & Detective", "mystery"),
    ("Fiction", "fiction"),
    ("Novels & Short Stories", "novel"),
    ("Science Fiction", "space"),
    ("Children's Fiction", "stories"),
    ("Children's Nonfiction", "discovery"),
)


def ensure_reader_categories(session):
    from src.bookloop.models import Category

    names = [name for name, _ in READER_CATEGORIES]
    existing = {name for (name,) in session.query(Category.name).filter(Category.name.in_(names))}
    session.add_all(Category(name=name) for name in names if name not in existing)
