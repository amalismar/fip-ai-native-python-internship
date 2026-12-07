# Study Schedule Optimizer

## Project Overview

The Study Schedule Optimizer is a Python-based application that helps students organise their study time across multiple subjects.

It considers students' available study periods, subject priorities, weekly study-hour targets, confidence levels, and missed study goals to generate an organised weekly timetable.

The system also validates the generated timetable to identify scheduling conflicts and exports the final schedule to a CSV file.

## Problem Statement

Students often struggle to manage multiple subjects, distribute their study hours effectively, and maintain consistent study routines.

Manually creating a timetable can lead to scheduling conflicts, poor time allocation, and neglected subjects.

This project addresses these challenges by automating timetable generation and adjusting subject priorities based on missed study goals.

## Key Features

- **Availability Management:** Loads the student's available study days and time periods from a CSV file.
- **Subject Management:** Reads registered subjects, their priorities, weekly study-hour targets, and confidence scores.
- **Adaptive Prioritisation:** Calculates subject priority scores using priority levels, confidence scores, and missed study hours.
- **Timetable Generation:** Automatically allocates study sessions based on subject rankings and available time slots.
- **Schedule Validation:** Checks for scheduling conflicts, invalid session durations, and insufficient breaks.
- **CSV Export:** Exports the generated timetable and any unallocated study hours.
- **Interactive CLI:** Provides a menu for accessing the application's main features.

## Technologies Used

- Python
- CSV for data storage and export
- Python standard library
- Pytest for automated testing
- Git and GitHub for version control

## How the System Works

1. The application loads the student's registered subjects and available study periods from CSV files.
2. It loads missed study hours recorded for individual subjects.
3. The priority module calculates a score for each subject using its priority level, confidence score, and missed study hours.
4. Subjects are ranked according to their calculated scores.
5. The scheduler allocates available study slots to subjects based on their rankings and weekly study-hour targets.
6. The validation module checks the generated timetable for scheduling conflicts and other constraints.
7. The export module saves the timetable and remaining unallocated study hours to a CSV file.

The adaptive prioritisation mechanism uses rule-based scoring rather than a machine learning model or external AI API.

## Project Structure

```text
study-schedule-optimizer/
│
├── data/
│   ├── availability.csv
│   ├── missed_goals.csv
│   ├── subjects.csv
│   └── generated_timetable.csv
│
├── src/
│   ├── availability.py
│   ├── export.py
│   ├── main.py
│   ├── priorities.py
│   ├── scheduler.py
│   └── subjects.py
│
├── tests/
│   ├── test_availability.py
│   ├── test_export.py
│   ├── test_missed_goals.py
│   ├── test_priorities.py
│   ├── test_scheduler.py
│   └── test_subjects.py
│
├── screenshots/
├── requirements.txt
└── README.md
```

## Installation and Setup

### Prerequisites

- Python 3 installed
- Git 

### Step 1: Clone the repository

```bash
git clone <your-github-repository-url>
```

### Step 2: Navigate to the project directory

```bash
cd study-schedule-optimizer
```

### Step 3: Install dependencies

```bash
python -m pip install -r requirements.txt
```

## Running the Application

From the project directory, run:

```bash
python src/main.py
```

The interactive menu provides the following options:

1. View registered subjects
2. View study availability
3. Generate study timetable
4. View adaptive priority rankings
5. Exit

Follow the menu prompts to use the application.

## Running Automated Tests

The project uses pytest for automated testing.

Install the dependencies if you have not already done so:

```bash
python -m pip install -r requirements.txt
```

Run all tests using:

```bash
python -m pytest -v
```

The test suite covers subject management, availability validation, priority calculations, missed study goals, timetable generation, and CSV export.

**Latest test result: 42 tests passed.**

## Sample Data

The application uses CSV files in the `data/` directory:

- `subjects.csv` – stores subject information and weekly study-hour targets.
- `availability.csv` – stores available study days and time periods.
- `missed_goals.csv` – stores missed study hours for each subject.
- `generated_timetable.csv` – stores the exported timetable.

The generated timetable file is created when the application successfully exports a schedule.

## Screenshots

- The interactive application menu.
- Registered subjects.
- Study availability.
- Generated timetable.
- Adaptive priority rankings.
- CSV timetable export.
- Automated test results.

## Presentation

This presentation explains the problem statement, the architecture of the system, its features, algorithm, implementation and testing

[View Study Schedule Optimizer Presentation (PDF)](docs/Study_Schedule_Optimizer_Presentation.pdf)

## Future Improvements

- A graphical user interface.
- More advanced scheduling and optimisation algorithms.
- Integration with calendar applications.
- Personalised study recommendations.
- A database for persistent student records.

## Repeatable Demo

Steps tp follow to demonstrate the project with the supplied sample data.

1. Open the project folder in your terminal.
2. Install the required dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

3. Start the application:

   ```bash
   python src/main.py
   ```

4. Select option `1` to view registered subjects.
5. Select option `2` to view available study periods.
6. Select option `4` to view adaptive subject priority rankings.
7. Select option `3` to generate the study timetable.
8. Review the generated timetable and its validation result.
9. Open `data/generated_timetable.csv` to inspect the exported timetable and any unallocated study hours.
10. Select option `5` to exit the application.

To repeat the demonstration, use the original sample CSV files in the `data` directory.

---

**Project:** Study Schedule Optimizer  
**Language:** Python  
**Testing:** Pytest