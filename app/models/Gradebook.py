from app.Exceptions import DuplicateStudentError, StudentNotFoundError
from app.models.Student import Student


# Class Gradebook
class Gradebook:
    """Manage the collection of student objects and subject definitions."""

    def __init__(self, subjects=None):
        self.subjects = []  # empty list of subjects
        self.students = {}  # dictionary

        # clean and store subjects
        if subjects is not None:
            for subject in subjects:
                subject = str(subject).strip().title()

                if subject != "" and not subject.isdigit():
                    if subject.lower() not in [item.lower() for item in self.subjects]:
                        self.subjects.append(subject)

    # ADD/REMOVE/SEARCH
    def add_student(self, student):
        """
        ADD A NEW STUDENT AND COLLECT GRADE FOR EVERY SUBJECT
        STORE THE STUDENT NAME AND GRADES IN MAIN GRADEBOOK DICTIONARY
        PREVENT DUPLICATE NAMES
        """
        print("\n-------ADD STUDENT-------")
        # only real student objects are allowed
        if not isinstance(student, Student):
            raise TypeError("Only Student can be added")

        name_key = student.name.lower()  # lowercase name is == name that is capitalised

        if name_key in self.students:
            raise DuplicateStudentError(f"Student '{student.name}' already exists")

        self.students[name_key] = student
        print("Student added successfully")

    def remove_student(self, name):
        """Remove a student from the grade book."""
        name_key = str(name).strip().lower()
        if name_key not in self.students:
            raise StudentNotFoundError(
                f"Student '{name}'was not found"
            )
        del self.students[name_key]  # delete the student's record
        print("Student removed successfully")
        return True

    def search_student(self, name):
        """
        SEARCH FOR STUDENT USING NAME AND SURNAME
        ALLOW THE USER TO TRY AGAIN IF STUDENT NAME IS NOT FOUND

        Return:
              The Students information or None if student is not in Gradebook
        """
        name_key = str(name).strip().lower()
        if name_key in self.students:
            return self.students[name_key]
        return None

    def sort_average(self, descending=True):
        """Sort the students grade by average."""
        students = list(self.students.values())
        n = len(students)

        # Bubble sort: repeatedly compare neighbours and swap if out of order
        for i in range(n - 1):
            swapped = False  # tracks whether this pass changed anything

            for j in range(n - 1 - i):
                first_average = students[j].calculate_average()
                second_average = students[j + 1].calculate_average()

                # decide the swap rule based on the requested order
                if descending:
                    should_swap = first_average < second_average
                else:
                    should_swap = first_average > second_average

                if should_swap:
                    students[j], students[j + 1] = (students[j + 1], students[j])
                    swapped = True
            if not swapped:  # no swap in a full pass means the list is already sorted
                break
        return students

    def display_summary(self):
        """Display all students and their reports."""
        if not self.students:
            print("No students found")
            return
        print("\n------------------------------------------------------GRADEBOOK SUMMARY------------------------------------------------------------------")

        for students in self.students.values():  # show the full report for every student
            students.display_student()

    def display_sorted_students(self, students):
        """Display students sorted in order."""
        if not students:
            print("No students to display")
            return

        for student in students:
            student.display_student()

    def display_subject_grades(self, subject):
        """Display all subject grades with highest and lowest mark."""
        actual_subject = None  # find the subject ignoring case

        for item in self.subjects:
            if item.lower() == subject.strip().lower():
                actual_subject = item
                break

        if actual_subject is None:
            print("Subject not found")
            return

        if not self.students:
            print("No students found")
            return

        subject_grades = []  # collect grades

        print(f"\n-----------GRADES FOR {subject.upper()}-----------\n")

        for student in self.students.values():
            if actual_subject in student.grades:
                grade = student.grades[actual_subject]
                print(f"{student.name}:{grade}")
                subject_grades.append(grade)
            else:
                print(f"{student.name}:No Grades entered")

        if subject_grades:
            print("Highest Grade:", max(subject_grades))
            print("Lowest Grade:", min(subject_grades))
        else:
            print("No grades available for this subject")
