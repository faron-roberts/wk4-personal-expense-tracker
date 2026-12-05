
# Lewis University
# Program: MS in Computer Science - AI
# Course: CPSC 50100 Programming Fundamentals
# Assignment: Week 4 - Personal Expense Tracker
# Tier: Base Level + Intermediate Level
# Student Name: Faron Roberts
# Student ID: L30184415
# Date: December 5, 2026

"""
Description:
    Saves expense records (date, description, amount, category) to expenses.csv
    and reads them back each time the program runs. The user can add any number
    of new expenses, search the saved expenses by keyword (case-insensitive),
    and see total spending per category, highest first. Uses the csv, os and
    datetime modules, try/except/finally, string slicing and f-string alignment.

Design notes:
    - Intermediate level replaces the plain-text file with csv, so build_record()
      returns the four fields as a list (csv.writer handles the commas and any
      quoting) instead of one comma-joined string.
    - Descriptions are cut to 30 characters, categories are saved in Title Case
      so "food" and "Food" are totalled together.
    - expenses.csv in this repository was produced by test sessions 1 and 2 below.

TEST RESULTS (actual program output, including prompts and typed answers)
------------------------------------------------------------

Session 1 - first run, no file exists yet, a bad amount (abc) and a >30 character description

===== Your Expense Records =====
No expenses on record yet.

How many expenses do you want to add? 2

--- Expense 1 ---
Description: Grocery shopping
Amount: abc
  That is not a valid number. Please try again.
Amount: 87.45
Category: food
Saved: 2026-12-05,Grocery shopping,87.45,Food

--- Expense 2 ---
Description: A very long description that exceeds thirty characters
Amount: 49.99
Category: health
Saved: 2026-12-05,A very long description that e,49.99,Health

===== Updated Expense Records =====
Date        Description                     Amount    Category
------------------------------------------------------------------
2026-12-05  Grocery shopping                $87.45    Food
2026-12-05  A very long description that e  $49.99    Health

Would you like to search your expenses? (yes/no): no

===== Spending by Category =====
Food            $  87.45
Health          $  49.99
================================

Thank you for using Expense Tracker. Goodbye!

------------------------------------------------------------

Session 2 - run again: both records persisted; add two more (three categories); search 'FOOD' (matches Food and Fast Food)

===== Your Expense Records =====
Date        Description                     Amount    Category
------------------------------------------------------------------
2026-12-05  Grocery shopping                $87.45    Food
2026-12-05  A very long description that e  $49.99    Health

How many expenses do you want to add? 2

--- Expense 1 ---
Description: Fast food dinner
Amount: 25.5
Category: food
Saved: 2026-12-05,Fast food dinner,25.50,Food

--- Expense 2 ---
Description: Bus pass
Amount: 28.5
Category: transport
Saved: 2026-12-05,Bus pass,28.50,Transport

===== Updated Expense Records =====
Date        Description                     Amount    Category
------------------------------------------------------------------
2026-12-05  Grocery shopping                $87.45    Food
2026-12-05  A very long description that e  $49.99    Health
2026-12-05  Fast food dinner                $25.50    Food
2026-12-05  Bus pass                        $28.50    Transport

Would you like to search your expenses? (yes/no): yes
Search keyword: FOOD

===== Search Results for 'FOOD' =====
Date        Description                     Amount    Category
------------------------------------------------------------------
2026-12-05  Grocery shopping                $87.45    Food
2026-12-05  Fast food dinner                $25.50    Food

===== Spending by Category =====
Food            $ 112.95
Health          $  49.99
Transport       $  28.50
================================

Thank you for using Expense Tracker. Goodbye!

------------------------------------------------------------

Session 3 - add 0 expenses; search with no matches

===== Your Expense Records =====
Date        Description                     Amount    Category
------------------------------------------------------------------
2026-12-05  Grocery shopping                $87.45    Food
2026-12-05  A very long description that e  $49.99    Health
2026-12-05  Fast food dinner                $25.50    Food
2026-12-05  Bus pass                        $28.50    Transport

How many expenses do you want to add? 0

===== Updated Expense Records =====
Date        Description                     Amount    Category
------------------------------------------------------------------
2026-12-05  Grocery shopping                $87.45    Food
2026-12-05  A very long description that e  $49.99    Health
2026-12-05  Fast food dinner                $25.50    Food
2026-12-05  Bus pass                        $28.50    Transport

Would you like to search your expenses? (yes/no): yes
Search keyword: zzz
No expenses matched 'zzz'.

===== Spending by Category =====
Food            $ 112.95
Health          $  49.99
Transport       $  28.50
================================

Thank you for using Expense Tracker. Goodbye!

------------------------------------------------------------

Session 4 - a record was corrupted by hand in the file: except clause runs, finally still runs

===== Your Expense Records =====
Date        Description                     Amount    Category
------------------------------------------------------------------
2026-12-05  Good row                        $10.00    Food

Sorry, something went wrong while running the tracker: list index out of range
Please check that expenses.csv has not been edited incorrectly.

Thank you for using Expense Tracker. Goodbye!
"""

import csv
import datetime
import os

FILENAME = "expenses.csv"
HEADER_ROW = ["Date", "Description", "Amount", "Category"]
MAX_DESCRIPTION_LENGTH = 30


# ---------------------------------------------------------------------------
# Function 1: build one expense record (a list of four text fields)
# ---------------------------------------------------------------------------
def build_record(description, amount, category):
    """Return [date, description (max 30 chars), amount (2 decimals), category]."""
    today_text = str(datetime.date.today())
    short_description = description[:MAX_DESCRIPTION_LENGTH]
    amount_text = f"{amount:.2f}"
    return [today_text, short_description, amount_text, category]


# ---------------------------------------------------------------------------
# Function 2: read every saved record from the CSV file
# ---------------------------------------------------------------------------
def load_records(filename):
    """Return the saved records as a list of rows (empty list if no file yet)."""
    records = []
    if not os.path.exists(filename):  # no file yet, so there is nothing to read
        return records
    try:
        with open(filename, "r", newline="") as file_object:
            for row in csv.reader(file_object):
                if len(row) == 0:  # skip blank lines
                    continue
                if row[0].strip() == HEADER_ROW[0]:  # skip the header row
                    continue
                records.append(row)
    except FileNotFoundError:  # second line of defense (file removed mid-run)
        return []
    return records


# ---------------------------------------------------------------------------
# Function 3: append one record to the CSV file (writes a header if file is new)
# ---------------------------------------------------------------------------
def save_record(filename, record):
    """Append one record to the CSV file, creating it with a header if needed."""
    is_new_file = not os.path.exists(filename)
    with open(filename, "a", newline="") as file_object:
        writer = csv.writer(file_object)
        if is_new_file:
            writer.writerow(HEADER_ROW)
        writer.writerow(record)


# ---------------------------------------------------------------------------
# Function 4: print records as an aligned table
# ---------------------------------------------------------------------------
def display_records(records):
    """Print the records in aligned columns, or a message if there are none."""
    if len(records) == 0:
        print("No expenses on record yet.")
        return
    print(f"{'Date':<12}{'Description':<32}{'Amount':<10}{'Category'}")
    print("-" * 66)
    for record in records:
        amount_text = "$" + record[2]
        print(f"{record[0]:<12}{record[1]:<32}{amount_text:<10}{record[3]}")


# ---------------------------------------------------------------------------
# Function 5: case-insensitive keyword search of description and category
# ---------------------------------------------------------------------------
def search_expenses(records, keyword):
    """Return the records whose description or category contains the keyword."""
    matches = []
    keyword_lower = keyword.strip().lower()
    for record in records:
        if keyword_lower in record[1].lower() or keyword_lower in record[3].lower():
            matches.append(record)
    return matches


# ---------------------------------------------------------------------------
# Function 6: total spending per category (list of tuples, highest first)
# ---------------------------------------------------------------------------
def get_total(category_total):
    """Return the total from a (category, total) tuple; used as the sort key."""
    return category_total[1]


def calculate_totals(records):
    """Return a list of (category, total) tuples sorted with the highest first."""
    totals = []
    for record in records:
        category = record[3]
        amount = float(record[2])
        found = False
        for index in range(len(totals)):
            if totals[index][0] == category:
                # Tuples cannot be changed, so replace the old one with a new total
                totals[index] = (category, totals[index][1] + amount)
                found = True
        if not found:
            totals.append((category, amount))
    totals.sort(key=get_total, reverse=True)
    return totals


# ---------------------------------------------------------------------------
# Helpers for user input
# ---------------------------------------------------------------------------
def ask_for_count(prompt):
    """Ask until the user enters a whole number that is 0 or more."""
    while True:
        entry = input(prompt).strip()
        if entry.isdigit():
            return int(entry)
        print("  Please enter a whole number (0 or more).")


def ask_for_amount(prompt):
    """Ask until the user enters a positive number."""
    while True:
        try:
            amount = float(input(prompt))
        except ValueError:
            print("  That is not a valid number. Please try again.")
            continue
        if amount > 0:
            return amount
        print("  The amount must be greater than zero.")


# ---------------------------------------------------------------------------
# Main program
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    try:
        # Show what is already saved
        print("===== Your Expense Records =====")
        records = load_records(FILENAME)
        display_records(records)

        # Collect and save the new expenses
        print()
        expense_count = ask_for_count("How many expenses do you want to add? ")
        for expense_number in range(1, expense_count + 1):
            print(f"\n--- Expense {expense_number} ---")
            description = input("Description: ").strip()
            amount = ask_for_amount("Amount: ")
            category = input("Category: ").strip().title()

            new_record = build_record(description, amount, category)
            save_record(FILENAME, new_record)
            print("Saved: " + ",".join(new_record))

        # Reload from the file so the list shows everything that was saved
        print("\n===== Updated Expense Records =====")
        records = load_records(FILENAME)
        display_records(records)

        # Optional keyword search
        print()
        wants_search = input("Would you like to search your expenses? (yes/no): ").strip().lower()
        if wants_search == "yes":
            keyword = input("Search keyword: ")
            matches = search_expenses(records, keyword)
            if len(matches) == 0:
                print(f"No expenses matched '{keyword.strip()}'.")
            else:
                print(f"\n===== Search Results for '{keyword.strip()}' =====")
                display_records(matches)

        # Spending by category
        print("\n===== Spending by Category =====")
        for category_name, category_total in calculate_totals(records):
            print(f"{category_name:<16}${category_total:>7.2f}")
        print("=" * 32)
    except Exception as error:
        print(f"\nSorry, something went wrong while running the tracker: {error}")
        print("Please check that expenses.csv has not been edited incorrectly.")
    finally:
        print("\nThank you for using Expense Tracker. Goodbye!")
