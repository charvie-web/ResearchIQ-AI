import sqlite3

DATABASE_NAME = "database/bioinsight.db"


def create_database():
    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS papers (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        filename TEXT UNIQUE,

        title TEXT,

        abstract TEXT,

        introduction TEXT,

        methods TEXT,

        results TEXT,

        discussion TEXT,

        conclusion TEXT,

        references_text TEXT,

        full_text TEXT
    )
    """)

    connection.commit()
    connection.close()


def save_paper(filename, sections, full_text):

    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    title = "\n".join(sections.get("Beginning", []))[:300]
    abstract = "\n".join(sections.get("Abstract", []))
    introduction = "\n".join(sections.get("Introduction", []))
    methods = "\n".join(sections.get("Methods", []))
    results = "\n".join(sections.get("Results", []))
    discussion = "\n".join(sections.get("Discussion", []))
    conclusion = "\n".join(sections.get("Conclusion", []))
    references_text = "\n".join(sections.get("References", []))

    cursor.execute("""
    INSERT OR REPLACE INTO papers (
        filename,
        title,
        abstract,
        introduction,
        methods,
        results,
        discussion,
        conclusion,
        references_text,
        full_text
    )
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        filename,
        title,
        abstract,
        introduction,
        methods,
        results,
        discussion,
        conclusion,
        references_text,
        full_text
    ))

    connection.commit()
    connection.close()


def get_all_papers():

    connection = sqlite3.connect(DATABASE_NAME)

    cursor = connection.cursor()

    cursor.execute("""
    SELECT id, filename, title
    FROM papers
    ORDER BY id DESC
    """)

    papers = cursor.fetchall()

    connection.close()

    return papers