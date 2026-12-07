from datetime import date

from app.models.student_record import StudentRecord


student = StudentRecord(
    student_id=1,
    admission_number="SPMS001",
    first_name="John",
    last_name="Smith",
    date_of_birth=date(2008, 5, 12),
    email="john@example.com",
    date_registered=date.today(),
    is_active=True
)

print(student)
print("Student name:", student.first_name, student.last_name)
print("Admission number:", student.admission_number)

