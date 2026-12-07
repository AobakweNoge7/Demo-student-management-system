
from app.database import check_connection
from app.services.grade_service import GradeService
from app.Exceptions import GradebookError


# SAFETY CHECK
if check_connection() != "STUDENTMANAGEMENTDB":
    raise RuntimeError("This test must use STUDENTMANAGEMENTDB.")


# Create the service
service = GradeService()


# Collect information
admission_number = input(
    "Enter Student Admission Number: "
)

assessment_id = int(
    input("Enter Assessment ID: ")
)

score = input(
    "Enter Score Obtained: "
)

feedback = input(
    "Enter Feedback (optional): "
)


# RECORD GRADE
print("\n----- GRADE SERVICE -----")

try:
    grade_id = service.record_grade(
        admission_number=admission_number,
        assessment_id=assessment_id,
        score_obtained=score,
        feedback=feedback
    )

    print("Grade recorded successfully!")
    print("Grade ID:", grade_id)

except GradebookError as error:
    print("Grade operation failed:", error)


# RETRIEVE GRADES
print("\n----- STUDENT ACADEMIC REPORT -----")

try:
    grades = service.get_grades_for_student(
        admission_number
    )

    if not grades:
        print("No assessment results found.")

    else:
        for grade in grades:

            print("\nStudent:",
                  grade["FirstName"],
                  grade["LastName"])

            print("Subject:", grade["SubjectName"])

            print("Assessment:", grade["AssessmentName"])

            print(
                f"Score: {grade['ScoreObtained']}"
                f" / {grade['MaxScore']}"
            )

            print(
                "Percentage:",
                grade["ScorePercentage"],
                "%"
            )

except GradebookError as error:
    print("Report retrieval failed:", error)
