# Custom Exceptions Classes
# All inherit from GradebookError
class GradebookError(Exception):
    pass


class StudentNotFoundError(GradebookError):
    pass


class InvalidGradeError(GradebookError):
    pass


class DuplicateStudentError(GradebookError):
    pass

class InvalidStudentError(GradebookError):
    pass

class AssessmentNotFoundError(GradebookError):
    """Raised when an assessment cannot be found."""
    pass


class StudentEnrollmentNotFoundError(GradebookError):
    """Raised when a student has no matching class enrollment."""
    pass


class DuplicateGradeError(GradebookError):
    """Raised when a grade already exists for an assessment."""
    pass

class GradeNotFoundError(GradebookError):
    """Raised when a student's grade cannot be found."""
    pass