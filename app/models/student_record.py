
from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class StudentRecord:
    """
    Represent a student record retrieved from SQL Server.
    """

    student_id: int
    admission_number: str
    first_name: str
    last_name: str
    date_of_birth: date | None
    email: str | None
    date_registered: date
    is_active: bool
