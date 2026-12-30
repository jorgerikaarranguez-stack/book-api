import sqlite3

# The file where all the books are saved
DATABASE_FILE = "books.db"


def get_connection():
    """Open a connection to the database."""
    connection = sqlite3.connect(DATABASE_FILE)
    # Lets us use column names, like row["title"]
    connection.row_factory = sqlite3.Row
    return connection


def create_table():
    """Create the books table if it doesn't exist yet."""
    connection = get_connection()
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS books (
                                             id INTEGER PRIMARY KEY AUTOINCREMENT,
                                             title TEXT NOT NULL,
                                             author TEXT NOT NULL,
                                             genre TEXT,
                                             status TEXT NOT NULL,
                                             rating INTEGER
        )
        """
    )
    connection.commit()
    connection.close()