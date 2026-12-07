
from decimal import Decimal

from app.database import check_connection

from app.repositories.grade_repository import GradeRepository

from app.Exceptions import (
    AssessmentNotFoundError,
    StudentEnrollmentNotFoundError,
    DuplicateGradeError,
    InvalidGradeError
)


# SAFETY CHECK
database = check_connection()

if database != "STUDENTMANAGEMENTDB":
    raise RuntimeError("Use STUDENTMANAGEMENTDB for this test.")


# Create repository object
repository = GradeRepository()


# Get information from the user
admission_number = input(
    "Enter Student Admission Number: "
).strip().upper()

assessment_id = int(
    input("Enter Assessment ID: ")
)

score = Decimal(
    input("Enter Score Obtained: ").strip()
)

feedback = input("Enter Feedback: ").strip() or None


# RECORD THE GRADE
print("\n----- RECORD GRADE -----")

try:
    grade_id = repository.record_grade(
        admission_number=admission_number,
        assessment_id=assessment_id,
        score_obtained=score,
        feedback=feedback
    )

    print("Grade recorded successfully!")
    print("Grade ID:", grade_id)

except (
    AssessmentNotFoundError,
    StudentEnrollmentNotFoundError,
    DuplicateGradeError,
    InvalidGradeError
) as error:

    print("Grade recording failed:", error)


# RETRIEVE STUDENT GRADES
print("\n----- STUDENT GRADE REPORT -----")

grades = repository.get_grades_for_student(
    admission_number
)

if not grades:
    print("No grades have been recorded for this student.")

else:

    for grade in grades:

        print("\nStudent:", grade["FirstName"],
              grade["LastName"])

        print("Subject:", grade["SubjectName"])

        print("Assessment:", grade["AssessmentName"])

        print(
            f"Score: {grade['ScoreObtained']}"
            f" / {grade['MaxScore']}"
        )

        print("Percentage:", grade["ScorePercentage"], "%")

        print("Weight:", grade["WeightPercentage"], "%")
