# Library Management System – Python

## Project Description

This project is a **Library Management System** developed in **Python** as part of a **Master’s level practical assignment**.

The objective is to design and implement a complete library system using:

- **Procedural programming** (no object-oriented programming)
- **JSON files** for data persistence
- **Business rules** for book borrowing
- **UML diagrams** for system modeling

The system allows managing books, registered students, and borrowing operations while enforcing predefined constraints.

---

## Features

### Book Management

- Add new books
- Display available and borrowed books
- Update book availability automatically

### Student Management

- Borrowers must be **registered students**
- Each student has:
  - Matricule
  - Full name
  - Academic level
  - Field Study
  - Speciality

### Borrowing Management

- A student can borrow **up to 3 books maximum**
- Each borrowed book must be returned **within 7 days**
- Automatic calculation of the return deadline
- Book availability updated after borrowing and returning

---

## Project Structure

library/
│
├── main.py
├── menu.py
│
├── src/
│ ├── book.py
│ ├── borrow.py
│ ├── student.py
│ ├── init.py
│
├── storage/
│ ├── book_record.json
│ ├── student_record.json
│ |── borrow_record.json
| |── connect.py
| └── init.py
│
└── README.md

---

## Data Storage

All data is stored in **JSON files** located in the `storage/` directory:

- `book_record.json` → books
- `student_record.json` → registered students
- `borrow_record.json` → borrowing records

Data is:

- Loaded at program startup
- Saved after each modification

This ensures **data persistence** between executions.

---

## Business Rules

- Only registered students can borrow books
- A student cannot borrow more than **3 books simultaneously**
- Each borrowing has a **maximum duration of 7 days**
- A book cannot be borrowed if it is already unavailable

---

## UML Diagrams

The system was modeled using UML diagrams to describe its structure and behavior:

- **Use Case Diagram**
- **Class Diagram (conceptual)**
- **Sequence Diagram**
- **Activity Diagram**

> Although UML class diagrams are used, the implementation strictly follows a **procedural approach**, as required by the assignment.

---

## How to Run the Project

1. Clone the repository:

```bash
git clone https://github.com/your-username/library-management-system.git
```

2. Navigate to the project directory:

```bash
cd library-management-system
```

3. Run the program:

```bash
python main.py
```

## Technologies Used

- Python 3
- JSON
- Standard Python libraries (os, json, datetime)

## Academic Context

This project was developed for educational purposes to demonstrate:

- Structured programming in Python
- File-based data persistence
- Implementation of real-world business rules
- System modeling using UML

## Authors

- Kwaye Gabriel
  _Master’s Students – Computer Science_

## License

This project is intended for academic and learning purposes.
