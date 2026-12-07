"""Original, spoiler-free summaries of books in the default catalogue."""

DEFAULT_BOOK_SUMMARIES = {
    "9780156012195": (
        "A pilot stranded in the Sahara meets a young prince who has travelled "
        "from a tiny planet. The prince's stories about his encounters turn a "
        "simple adventure into a reflection on friendship, love and what adults overlook."
    ),
    "9780747532699": (
        "Harry discovers on his eleventh birthday that he is a wizard. At Hogwarts "
        "he finds friendship and a place to belong, then follows clues to a secret "
        "hidden inside the castle."
    ),
    "9780547928227": (
        "Bilbo Baggins leaves his comfortable home to help a company of dwarves "
        "reclaim their mountain from the dragon Smaug. The journey tests his "
        "resourcefulness and changes what he thinks courage looks like."
    ),
    "9780141439518": (
        "Elizabeth Bennet clashes with the reserved Mr Darcy as her family navigates "
        "expectations about marriage and money. Their exchanges make for a witty "
        "novel about first impressions, social class and the difficulty of judging people fairly."
    ),
    "9780451524935": (
        "Winston Smith works for a regime that rewrites the past and monitors everyday "
        "life. His attempts to keep a private record and form a personal connection "
        "bring him into conflict with the Party."
    ),
    "9780132350884": (
        "Robert C. Martin uses practical examples to show how naming, small functions, "
        "tests and refactoring make code easier for other people to read and change. "
        "The examples use Java, while the principles apply more broadly."
    ),
    "9780135957059": (
        "Andrew Hunt and David Thomas share practical habits for writing maintainable "
        "software, debugging systematically and learning on the job. The book is "
        "addressed to developers working across languages and tools."
    ),
    "9780743273565": (
        "Nick Carraway moves to Long Island and is drawn into the world of his wealthy "
        "neighbour Jay Gatsby. Gatsby's hope of reconnecting with Daisy Buchanan "
        "reveals the distance between ambition and belonging in 1920s America."
    ),
}


def populate_default_summaries(session):
    from src.bookloop.models import Book

    books = session.query(Book).filter(
        Book.isbn.in_(DEFAULT_BOOK_SUMMARIES), Book.summary.is_(None)
    )
    for book in books:
        book.summary = DEFAULT_BOOK_SUMMARIES[book.isbn]
