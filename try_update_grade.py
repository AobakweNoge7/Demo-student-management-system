
from app.database import check_connection
from app.services.grade_service import GradeService
from app.Exceptions import GradebookError


# STEP 1: Ensure we use the test database
database = check_connection()

if database != "STUDENTMANAGEMENTDB":
    raise RuntimeError(
        "This test must use STUDENTMANAGEMENTDB."
    )


# STEP 2: Create GradeService
service = GradeService()


# STEP 3: Collect update information
admission_number = input(
    "Enter Student Admission Number: "
).strip()

assessment_id = int(
    input("Enter Assessment ID: ")
)

new_score = input(
    "Enter Corrected Score: "
)

feedback = input(
    "Enter Updated Feedback: "
)


# STEP 4: Update the existing grade
print("\n----- UPDATE STUDENT GRADE -----")

try:
    grade_id = service.update_grade(
        admission_number=admission_number,
        assessment_id=assessment_id,
        score_obtained=new_score,
        feedback=feedback
    )

    print("Grade updated successfully!")
    print("Grade ID:", grade_id)

except GradebookError as error:
    print("Grade update failed:", error)


# STEP 5: Retrieve the updated results
print("\n----- UPDATED STUDENT RESULTS -----")

grades = service.get_grades_for_student(admission_number)

if not grades:
    print("No grades found.")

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

        print("Feedback:", grade.get("Feedback"))
