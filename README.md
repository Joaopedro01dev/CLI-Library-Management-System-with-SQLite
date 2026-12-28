# CLI Library Management System with SQLite

A command-line library management system written in Python, with data stored in a SQLite database.

The in-app text is in Portuguese.

## Features

- Add, list, search, update and delete books
- Add, list, update and delete readers
- Lend and return books; a book can only be lent to one reader at a time
- List the books a reader currently has
- Report of loans older than 30 days

## Getting started

You only need **Python 3**. SQLite is included with Python, so there is nothing else to install.

```bash
git clone https://github.com/Joaopedro01dev/CLI-Library-Management-System-with-SQLite.git
cd CLI-Library-Management-System-with-SQLite
python main.py
```

## Usage

Type the number of an option in the menu and follow the instructions:

| Option | Action |
|---|---|
| 1 to 5 | Add, list, search, update or delete books |
| 6 to 9 | Add, list, update or delete readers |
| 10 | Lend a book |
| 11 | Return a book |
| 12 | List the active loans of a reader |
| 13 | Show loans older than 30 days |
| 0 | Exit |

Books and readers are identified by their ID, shown in the lists. When updating, press Enter to keep the current value.

## Database

Data is saved in `library.db`, in the folder where you run the app. It has three tables:

| Table | Columns |
|---|---|
| `book` | `id`, `title`, `author` |
| `reader` | `id`, `name` |
| `loan` | `id`, `reader_id`, `book_id`, `loan_date`, `return_date` |

Each loan links one reader to one book. While `return_date` is empty, the book is on loan.

## Project structure

```text
CLI-Library-Management-System-with-SQLite/
├── main.py
├── database.py
├── init_db.py
├── LICENSE
└── README.md
```

- `main.py`: shows the menu and reads the user's input
- `database.py`: runs the database queries
- `init_db.py`: creates the database tables

## License

Released under the MIT License. See [LICENSE](LICENSE) for details.
