# student.py

class Student:
    """
    Represents a student and their subject marks.
    """

    def __init__(self, roll_no, name, english, maths, science):
        self.roll_no = roll_no
        self.name = name
        self.english = english
        self.maths = maths
        self.science = science