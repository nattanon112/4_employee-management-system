# Employee Management System

A command-line Employee Management System built with Python and JSON storage.

## About This Project

This project is a CLI-based application designed to manage employee records using Python.

It demonstrates CRUD operations, JSON file handling, input validation, exception handling, modular programming, and unit testing.

## Features

- Add new employees
- View all employees
- Search employees by Employee ID
- Update employee information
- Delete employee records
- Prevent duplicate Employee IDs
- Save employee data into JSON files
- Load existing data from JSON files
- Validate user inputs
- Unit testing with unittest

## Technologies

- Python
- JSON
- VS Code
- Git
- Virtual Environment
- unittest

## Project Structure

```text
employee-management-system/
├── app/
│   ├── __init__.py
│   ├── __main__.py
│   ├── cli.py
│   ├── employee_service.py
│   ├── storage.py
│   └── validators.py
├── data/
│   └── employees.json
├── tests/
│   ├── __init__.py
│   └── test_employee_service.py
├── .gitignore
├── README.md
└── requirements.txt
```

## Getting Started

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd employee-management-system
```

### 2. Create Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate Environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Run Application

```bash
python -m app
```

### 6. Run Tests

```bash
python -m unittest discover -s tests -v
```
