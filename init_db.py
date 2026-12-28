import sqlite3

def create_tables(con):
    cur = con.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS book (
            id INTEGER PRIMARY KEY,
            title TEXT NOT NULL,
            author TEXT NOT NULL
        );
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS reader(
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL        
        );
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS loan(
            id INTEGER PRIMARY KEY,
            reader_id INTEGER,
            book_id INTEGER,
            loan_date TEXT NOT NULL,
            return_date TEXT,

            FOREIGN KEY (reader_id) REFERENCES reader(id),
            FOREIGN KEY (book_id) REFERENCES book(id)       
        );
    """)

    cur.close()

if __name__ == "__main__":
    con = sqlite3.connect("library.db")
    create_tables(con)
    con.close()
