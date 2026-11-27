# Student Record Manager | Python

A lightweight, command-line application for organizing and maintaining student records. The program uses a modular Python structure and local JSON storage, allowing information to remain saved even after the application is closed.

## Overview

Student Record Manager provides a simple way to handle student information without requiring external libraries or a database server. Users interact with the system through a terminal-based menu.

### Available Operations

| Operation | Functionality |
| :--- | :--- |
| Create | Register a new student |
| View | Access existing student records |
| Edit | Modify previously saved information |
| Remove | Delete a selected student record |
| Find | Locate a student using a unique ID |

## Getting Started

Make sure Python 3 is installed on your computer.

Download or clone this repository:

```bash
git clone YOUR_REPOSITORY_URL
```

Navigate to the downloaded directory:

```bash
cd StudentManagementSystem
```

Start the program:

```bash
python main.py
```

No additional packages need to be installed.

## Application Architecture

The application is divided into separate files to keep the code organized and easier to maintain.

```text
StudentManagementSystem/
    main.py
    students.py
    database.py
    students.json
```

**main.py**  
Handles user interaction and controls the execution of the application.

**students.py**  
Contains the functions responsible for processing student records.

**database.py**  
Manages reading and writing information using JSON.

**students.json**  
Acts as the application's local storage.

## How It Works

1. The application loads previously saved student information.
2. The user selects an operation from the main menu.
3. The corresponding function processes the request.
4. Changes are stored in the JSON file.

## Technical Concepts

The development of this application involved several fundamental Python concepts:

- Modular programming
- Function implementation
- Persistent data storage
- Reading and writing files
- Exception handling
- Data manipulation
- CRUD functionality

## Learning Objectives

This application was developed as part of a programming assignment. Its main objective is to demonstrate how basic Python concepts can be combined to build a functional record management application.

The project also focuses on separating program responsibilities into different modules rather than placing the entire implementation inside a single file.

---

**Language:** Python 3  
**Interface:** Command Line  
**Storage Format:** JSON  
**Project Type:** Educational
