# Week 7: Object-Oriented Programming – Internship Management System

## Overview

This project is a simple Internship Management System built using Python Object-Oriented Programming (OOP).

## Features

- Create intern objects.
- Create internship programme objects.
- Store intern information.
- Add interns to an internship programme.
- Remove interns using their email addresses.
- Display individual intern details.
- Display all interns registered in a programme.
- Update intern departments.
- Validate object attributes and method inputs.

## OOP Concepts Demonstrated

- Classes and objects.
- Attributes and methods.
- Constructors using `__init__()`.
- Encapsulation using internal attributes.
- Object relationships.
- Input validation.
- Basic inheritance demonstrated through an optional `PaidIntern` subclass.

## Project Structure

```text
week-07/
├── internship_system.py
├── class_diagram.md
├── test_cases.md
└── README.md
```


```

## Classes

### Intern

Represents an individual intern and stores their personal and internship information.

### Internship

Represents an internship programme and manages the interns registered under it.

## When Are Classes More Useful Than Loose Functions?

Classes are useful when an application needs to represent entities that have their own data and behaviours.

For example, an intern has attributes such as a name, email and department, alongside behaviours such as displaying and updating their details.

Instead of passing this information between several unrelated functions, a class keeps the relevant attributes and methods together.

