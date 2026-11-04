# Project 2: File-Based Expense Tracker

## Overview

The Expense Tracker is a Python command-line application that allows users to record, view and summarize their expenses.

The application uses a CSV file to store expense records, ensuring that information remains available between sessions.

## Features

* Add new expenses.
* Categorize expenses.
* View all recorded expenses.
* Calculate total spending.
* Generate spending summaries by category.
* Save expense records to a CSV file.
* Handle invalid inputs and common file errors.
* Automatically create the CSV file if it does not exist.

## Expense Categories

* Food
* Transportation
* Education
* Shopping
* Bills
* Health
* Entertainment
* Other


## Concepts

* Python
* CSV file handling
* String methods
* File paths using pathlib
* Exception handling (`try`, `except`, `finally`)
* Functions
* Loops and conditional statements
* Date validation



## Data Storage

Expense records are stored in `expenses.csv`.

Each record contains:

* Date
* Description
* Category
* Amount

The CSV file is updated whenever a new expense is added.

## Error Handling

The application handles common errors, including:

* Invalid menu selections.
* Empty descriptions.
* Invalid amounts.
* Invalid dates.
* Missing CSV files.
* File reading and writing errors.


