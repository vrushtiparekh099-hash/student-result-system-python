# validation.py

import csv
import os

FILE_NAME = "students.csv"


# -----------------------------
# Create CSV File if Not Exists
# -----------------------------
def create_file():

    if not os.path.exists(FILE_NAME):

        with open(FILE_NAME, "w", newline="") as file:

            writer = csv.writer(file)

            writer.writerow([
                "Roll Number",
                "Student Name",
                "English",
                "Maths",
                "Science",
                "Total",
                "Percentage",
                "Grade"
            ])


# -----------------------------
# Validate Student Name
# -----------------------------
def validate_name(name):

    if name.strip() == "":
        print("❌ Name cannot be empty.")
        return False

    if not name.replace(" ", "").isalpha():
        print("❌ Name should contain only alphabets.")
        return False

    return True


# -----------------------------
# Validate Roll Number
# -----------------------------
def validate_roll(roll):

    if roll.strip() == "":
        print("❌ Roll Number cannot be empty.")
        return False

    if not roll.isdigit():
        print("❌ Roll Number must contain only numbers.")
        return False

    return True


# -----------------------------
# Validate Marks
# -----------------------------
def validate_marks(marks):

    try:

        marks = int(marks)

        if 0 <= marks <= 100:
            return True

        print("❌ Marks should be between 0 and 100.")
        return False

    except ValueError:

        print("❌ Marks must be a number.")
        return False


# -----------------------------
# Check Duplicate Roll Number
# -----------------------------
def roll_exists(roll):

    create_file()

    with open(FILE_NAME, "r", newline="") as file:

        reader = csv.reader(file)

        next(reader)      # Skip Header

        for row in reader:

            if row[0] == roll:
                return True

    return False