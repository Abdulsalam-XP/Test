To-Do List App

A to-do list application built with Python.

========================================
REQUIREMENTS
========================================

  - Python 3.10 or higher
  - pip (comes with Python)

========================================
INSTALLATION
========================================

1. Install Python

   If you don't have Python installed, download it from:
   https://www.python.org/downloads/

   During installation, make sure to check "Add Python to PATH"
   before clicking Install.

   To verify Python is installed, open a terminal and run:
       python --version


2. Install the required packages

   Open a terminal in the project folder and run:
       pip install customtkinter matplotlib

   That's all you need. Both packages will install their own
   dependencies automatically.


3. Run the app

   In the same terminal, run:
       python main.py

   The app window will open.

========================================
FIRST TIME SETUP
========================================

  1. Click "Create an account" on the login screen
  2. Enter a username and a password (minimum 6 characters)
  3. You'll be taken back to the login screen automatically
  4. Log in with your new credentials

========================================
FEATURES
========================================

  - Add, edit, and delete tasks
  - Set optional due dates and times (DD-MM-YYYY, 12-hour format)
  - Tasks automatically flip to Late status when their due date passes
  - Color-coded task cards:
      White  — pending, no deadline pressure
      Orange — due within the next 24 hours
      Red    — overdue or marked late
      Green  — done
  - Alert popup on login if any tasks are due within 24 hours
  - Statistics screen with a donut chart and bar chart breakdown
  - Data is saved to data.json in the project folder — tasks and
    accounts persist between runs

========================================
PROJECT FILES
========================================

  main.py        — Entry point, launches the app window
  screens.py     — All UI screens (login, register, dashboard, add/edit task)
  logic.py       — All data logic (users, tasks, save/load JSON)
  taskAlerts.py  — Alert popup and statistics screen
  data.json      — Auto-generated file where all data is saved
