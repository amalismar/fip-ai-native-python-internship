"""A File-Based Expense Tracker"""

import csv  # A comma-seperated values (CSV) file is a common format for storing tabular data.
from dbm import error
from pathlib import Path # A Path object represents a filesystem path.
from datetime import datetime # A datetime object represents a date and time.


#TO get the folder where the script is located, we can use the Path(__file__).parent attribute. This will give us a Path object representing the parent directory of the script file.
BASE_DIR = Path(__file__).parent

# Define the path to the expenses.csv file in the same directory as the script.
EXPENSES_FILE = BASE_DIR / "expenses.csv"

# Available categories for expenses
CATEGORIES = ["Food", "Transportation", "Entertainment", "Utilities", "Other"]



### Initialization: Create the expenses.csv file if it doesn't exist and write the header row.
def initialize_expenses_file():
  """
  Initializes the expenses.csv file by creating it if it doesn't exist and writing the header row.
  """
  if not EXPENSES_FILE.exists():
    try:
      pass
    except Exception as e:
      print(f"An error occurred: {e}")
      with open(EXPENSES_FILE, mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Date", "Category", "Amount", "Description"])

      print(f"Created {EXPENSES_FILE} successfully")
    except OSError as error:
      print(f"Error creating {EXPENSES_FILE}: {error}")


### Loading Expenses: Read the expenses from the expenses.csv file and return them as a list of dictionaries.
def load_expenses():
  """Reads the expenses from the expenses.csv file and returns them as a list of dictionaries."""
  expenses = []
  try:
    with open(EXPENSES_FILE, mode="r", newline="") as file:
      reader = csv.DictReader(file)
      required_fields = {"Date", "Category", "Amount", "Description"}

      if not required_fields.issubset(reader.fieldnames or []):
        raise ValueError(
          f"{EXPENSES_FILE} is missing required fields. Please ensure the file has the correct header row."
        )

      for row in reader:
        try:
          amount = float(row["Amount"])
          if amount <= 0:
            raise ValueError(
              f"Invalid amount '{row['Amount']}' in row: {row}. Amount must be a positive number."
            )

          expenses.append({
            "Date": row["Date"],
            "Category": row["Category"],
            "Amount": amount,
            "Description": row["Description"]
          })
        except (ValueError, KeyError):
          print(f"Warning: An invalid amount or missing field in row: {row}. Skipping this row.")
  except FileNotFoundError:
    print(f"Warning: {EXPENSES_FILE} not found. No expenses loaded.")
    initialize_expenses_file()  # Create the file if it doesn't exist
  except (OSError, csv.Error, ValueError) as error:
    print(f"Error reading {EXPENSES_FILE}: {error}")

  return expenses


### Saving Expenses: Write the expenses to the expenses.csv file.
def save_expenses(expenses):
  """Writes the expenses to the expenses.csv file."""

  file_exists = EXPENSES_FILE.exists()

  try:
    with open(EXPENSES_FILE, mode="w", newline="") as file:
      writer = csv.DictWriter(file, fieldnames=["Date", "Category", "Amount", "Description"])
      if not file_exists or EXPENSES_FILE.stat().st_size == 0:  # Check if the file is empty
        writer.writeheader()  # Write the header row if the file is empty
      
      writer.writerows(expenses)

  except OSError as error:
    print(f"Error writing to {EXPENSES_FILE}: {error}")



### Adding an Expense: Add a new expense to the expenses list and save it to the expenses.csv file.
def add_expense():
  """"Prompts the user for expense details, adds the expense to the expenses list, and saves it to the expenses.csv file."""
  date_str = input("Enter the date (YYYY-MM-DD) or leave blank for today: ")
  if not date_str:
    date_str = datetime.now().strftime("%Y-%m-%d")
  else:
    try:
      datetime.strptime(date_str, "%Y-%m-%d")  # Validate date format
    except ValueError:
      print("Invalid date format. Please use YYYY-MM-DD.")
      return

  print("Available categories:", ", ".join(CATEGORIES))
  category = input("Enter the category: ")
  if category not in CATEGORIES:
    print(f"Invalid category. Please choose from: {', '.join(CATEGORIES)}")
    return

  try:
    amount = float(input("Enter the amount: "))
    if amount <= 0:
      raise ValueError
  except ValueError:
    print("Invalid amount. Please enter a positive number.")
    return

  description = input("Enter a description: ")

  expense = {
    "Date": date_str,
    "Category": category,
    "Amount": amount,
    "Description": description
  }

  expenses = load_expenses()
  expenses.append(expense)
  save_expenses(expenses)
  print("Expense added successfully.")


### Viewing Expenses: Display the expenses in a tabular format.
def view_expenses():
  """Displays the expenses in a tabular format."""
  expenses = load_expenses()
  if not expenses:
    print("No expenses found.")
    return

  print(f"{'Date':<12} {'Category':<15} {'Amount':<10} {'Description':<25}")
  print("-" * 60)
  for expense in expenses:
    print(f"{expense['Date']:<12} {expense['Category']:<15} {expense['Amount']:<10.2f} {expense['Description']:<25}")


### Calculate total expenses for a specific category or overall.
def calculate_total_expenses():
  """Calculates and displays the total expenses for a specific category or overall."""
  expenses = load_expenses()
  if not expenses:
    print("No expenses found.")
    return

  category = input("Enter a category to calculate total (or leave blank for overall): ")
  if category and category not in CATEGORIES:
    print(f"Invalid category. Please choose from: {', '.join(CATEGORIES)}")
    return

  total = sum(expense["Amount"] for expense in expenses if not category or expense["Category"] == category)
  if category:
    print(f"Total expenses for {category}: {total:.2f}")
  else:
    print(f"Total overall expenses: {total:.2f}")


### Display the categories and their corresponding total expenses.
def display_category_totals():
  """Displays the categories and their corresponding total expenses."""
  expenses = load_expenses()
  if not expenses:
    print("No expenses found.")
    return

  category_totals = {category: 0 for category in CATEGORIES}
  for expense in expenses:
    if expense["Category"] in category_totals:
      category_totals[expense["Category"]] += expense["Amount"]

  print(f"{'Category':<15} {'Total Amount':<15}")
  print("-" * 30)
  for category, total in category_totals.items():
    print(f"{category:<15} {total:<15.2f}")



### Main Menu: Display the main menu and handle user input.
def main_menu():
    """Displays the main menu and handles user input."""
    initialize_expenses_file()  # Ensure the expenses file is initialized

    try:
      while True:
        print("\nExpense Tracker Menu:")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Calculate Total Expenses")
        print("4. Display Category Totals")
        print("5. Exit")
    
        choice = input("Enter your choice (1-5): ")
    
        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            calculate_total_expenses()
        elif choice == "4":
            display_category_totals()
        elif choice == "5":
            print("Exiting the Expense Tracker. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 5.")

    except KeyboardInterrupt:
        print("\nExiting the Expense Tracker. Goodbye!")
    finally:    # Ensure that the program exits gracefully and saves any necessary data.
        print("Thank you for using the Expense Tracker. Goodbye!")

if __name__ == "__main__":
    main_menu()