from app.Exceptions import InvalidGradeError


# STUDENT CLASS
class Student:
    """Represent one student and the grades recorded for that student."""

    def __init__(self, name, grades=None):
        name = str(name).strip()  # convert to string and remove spaces
        self.name = name.title()
        self.grades = {}

        # if grades were supplied, add them one by one in the empty dictionary
        if grades is not None:
            for subject, grade in grades.items():
                self.add_grade(subject, grade)

    def add_grade(self, subject, grade):
        """Add or replace subject grade after validating it."""
        subject = str(subject).strip().title()  # standardise the subject name and capitalise

        if subject == "" or subject.isdigit():  # reject empty or purely numeric names
            print("Invalid subject name")
            return

        try:  # make sure grade is a whole number
            grade = int(grade)
        except (ValueError, TypeError):
            raise InvalidGradeError("Grade must be a whole number between 0 and 100")

        if not 0 <= grade <= 100:
            raise InvalidGradeError("Grade must be between 0 and 100")

        self.grades[subject] = grade
        print(f"{subject} grade recorded successfully.")

    def calculate_average(self):
        """
        CALCULATE AVERAGE STUDENT GRADES
        Return:
              The Average, or 0 when Grades are empty
        """
        if not self.grades:  # if dictionary is empty return 0 to prevent zero division error
            return 0
        return sum(self.grades.values()) / len(self.grades)  # sum of all grades divided by the number of subjects

    def display_student(self):
        """
        DISPLAY A STUDENT'S NAME, GRADES AND AVERAGE
        """
        print("\n------STUDENT REPORT------")
        print("Student Name:", self.name)
        if self.grades:  # print each subject with its grade
            for subject, grade in self.grades.items():
                print(f"{subject}:{grade}")
        else:
            print("Grades: No Grades Entered")
        print(f"Average: {self.calculate_average():.1f}")  # Display average rounded to one decimal place
