# result.py

class Result:

    @staticmethod
    def total(student):
        return student.english + student.maths + student.science

    @staticmethod
    def percentage(student):
        return Result.total(student) / 3

    @staticmethod
    def grade(student):

        # Fail if any subject is below 35
        if (
            student.english < 35 or
            student.maths < 35 or
            student.science < 35
        ):
            return "Fail"

        per = Result.percentage(student)

        if per >= 90:
            return "A+"
        elif per >= 80:
            return "A"
        elif per >= 70:
            return "B"
        elif per >= 60:
            return "C"
        elif per >= 50:
            return "D"
        else:
            return "Fail"