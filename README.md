# Library Management System

A complete, beginner-friendly, menu-driven **Library Management System** built with Python 3 and CSV file storage. This project is designed for final-year Computer Science students who want to demonstrate Object-Oriented Programming, file handling, CRUD operations, modular programming, and clean project structure in a GitHub portfolio.

## Project Description

The Library Management System helps manage books, members, issuing, returning, and dashboard statistics through a console-based interface. All data is stored in CSV files, so records remain available even after the application is closed and restarted.

The code is intentionally written in a clean and readable style so it can be explained during placement interviews and extended in future versions.

## Features

- Add, view, search, update, and delete books
- Add and view library members
- Issue books to registered members
- Return issued books
- Prevent duplicate book IDs
- Prevent duplicate member IDs
- Prevent issuing unavailable books
- Automatically update book availability
- Track issue and return history
- Store persistent data in CSV files
- Display a statistics dashboard
- Manage book categories through book records
- Search books by ID or title
- Beginner-friendly OOP structure
- No external Python libraries required

## Technologies Used

- Python 3
- CSV file handling
- Object-Oriented Programming
- Modular programming
- Console-based menu system

## Folder Structure

```text
Library-Management-System/
│
├── main.py
├── library.py
├── book.py
├── member.py
├── books.csv
├── members.csv
├── issue_history.csv
├── README.md
└── screenshots/
```

## Installation Steps

1. Download or clone this repository.
2. Make sure Python 3 is installed on your system.
3. Open a terminal or command prompt.
4. Move into the project folder:

```bash
cd Library-Management-System
```

## How to Run

Run the application with:

```bash
python main.py
```

On some systems, use:

```bash
python3 main.py
```

## Menu Preview

```text
===================================
LIBRARY MANAGEMENT SYSTEM
===================================
1. Add Book
2. View Books
3. Search Book
4. Update Book
5. Delete Book
6. Add Member
7. View Members
8. Issue Book
9. Return Book
10. Dashboard
11. Exit
===================================
```

## Sample Output

```text
===================================
LIBRARY DASHBOARD
===================================
Total Books     : 5
Available Books : 3
Issued Books    : 2
Total Members   : 3
-----------------------------------
Books by Category
Algorithms      : 1
Database        : 1
Programming     : 3
===================================
```

## CSV Files

The project uses three CSV files:

- `books.csv` stores book details and availability status.
- `members.csv` stores library member details.
- `issue_history.csv` stores issue and return transactions.

These files are automatically checked when the program starts. If a CSV file is missing, the application creates it with the required headers.

## Screenshots

Add screenshots of the console output inside the `screenshots/` folder.

Suggested screenshots:

- Main menu
- Book list
- Issue book flow
- Return book flow
- Dashboard

## Future Enhancements

- Add login system for admin and librarian users
- Add due dates and fine calculation
- Add export reports feature
- Add advanced search filters by author and category
- Add GUI using Tkinter
- Add database support using SQLite or MySQL
- Add automated unit tests

## Author

**Your Name**

- GitHub: `https://github.com/your-username`
- LinkedIn: `https://www.linkedin.com/in/your-profile`

## License

This project is open-source and free to use for learning and portfolio purposes.

