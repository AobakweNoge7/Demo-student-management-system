
from datetime import date

from app.database import check_connection
from app.repositories.student_repository import StudentRepository


# Safety check: only use our test database
if check_connection() != "STUDENTMANAGEMENTDB":
    raise RuntimeError("This test must use STUDENTMANAGEMENTDB.")


repository = StudentRepository()

admission_number = "SPMS-REPO-TEST-001"

# 1. Register a student if not already present
student = repository.find_by_admission_number(admission_number)

if student is None:

    student_id, enrollment_id = repository.register_student(
        admission_number=admission_number,
        first_name="John",
        last_name="Smith",
        class_id=1,          # Replace with your actual ClassID
        academic_year_id=1,  # Replace with your actual AcademicYearID
        date_of_birth=date(2008, 5, 12),
        email="john@example.com"
    )

    print("Student registered!")
    print("Student ID:", student_id)
    print("Enrollment ID:", enrollment_id)

else:
    print("Student already exists.")
    print("Student ID:", student.student_id)


# 2. Search for the student
student = repository.find_by_admission_number(admission_number)

print("\nSEARCH RESULT")
print(student)


# 3. Update the student
updated = repository.update_student(
    admission_number=admission_number,
    first_name="Jonathan",
    last_name="Smith",
    date_of_birth=date(2008, 5, 12),
    email="jonathan@example.com"
)

print("\nUPDATE RESULT:", updated)


# 4. Search again to verify the update
updated_student = repository.find_by_admission_number(admission_number)

print("\nUPDATED STUDENT")
print(updated_student)
