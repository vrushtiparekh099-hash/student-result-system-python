# ranking.py

import csv

FILE_NAME = "students.csv"


def display_ranking():

    try:

        students = []

        with open(FILE_NAME, "r", newline="") as file:

            reader = csv.reader(file)

            next(reader)      # Skip Header

            for row in reader:

                students.append({
                    "roll": row[0],
                    "name": row[1],
                    "english": int(row[2]),
                    "maths": int(row[3]),
                    "science": int(row[4]),
                    "total": int(row[5]),
                    "percentage": float(row[6]),
                    "grade": row[7]
                })

        if len(students) == 0:

            print("\nNo Student Records Found.")
            return

        students.sort(
            key=lambda student: student["percentage"],
            reverse=True
        )

        print("\n" + "=" * 60)
        print("               STUDENT RANKING")
        print("=" * 60)

        print("{:<6} {:<10} {:<20} {:<12} {:<8}".format(
            "Rank",
            "Roll",
            "Name",
            "Percentage",
            "Grade"
        ))

        print("-" * 60)

        rank = 1

        for student in students:

            print("{:<6} {:<10} {:<20} {:<12.2f} {:<8}".format(
                rank,
                student["roll"],
                student["name"],
                student["percentage"],
                student["grade"]
            ))

            rank += 1

        print("=" * 60)

    except FileNotFoundError:

        print("\nstudents.csv file not found.")