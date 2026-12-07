SET NOCOUNT ON;

DECLARE @AcademicYearID INT;
DECLARE @ClassID INT;
DECLARE @SubjectID INT;
DECLARE @TeacherID INT;
DECLARE @TermID INT;
DECLARE @AssignmentID INT;
DECLARE @AssessmentID INT;

IF NOT EXISTS (SELECT 1 FROM dbo.AcademicYears WHERE YearName = N'SPMS-DEMO-2026')
BEGIN
    INSERT INTO dbo.AcademicYears (YearName, StartDate, EndDate, IsCurrent)
    VALUES (N'SPMS-DEMO-2026', '2026-01-01', '2026-12-31', 0);
END;
SELECT @AcademicYearID = AcademicYearID
FROM dbo.AcademicYears WHERE YearName = N'SPMS-DEMO-2026';

IF NOT EXISTS (SELECT 1 FROM dbo.Classes WHERE ClassName = N'DEMO Form 1A')
BEGIN
    INSERT INTO dbo.Classes (ClassName, GradeLevel, Description)
    VALUES (N'DEMO Form 1A', N'Form 1', N'Demo class for SPMS development and testing');
END;
SELECT @ClassID = ClassID FROM dbo.Classes WHERE ClassName = N'DEMO Form 1A';

IF NOT EXISTS (SELECT 1 FROM dbo.Subjects WHERE SubjectCode = N'DEMO-MATH')
BEGIN
    INSERT INTO dbo.Subjects (SubjectCode, SubjectName, Description)
    VALUES (N'DEMO-MATH', N'DEMO Mathematics', N'Demo subject for SPMS development and testing');
END;
SELECT @SubjectID = SubjectID FROM dbo.Subjects WHERE SubjectCode = N'DEMO-MATH';

IF NOT EXISTS (SELECT 1 FROM dbo.Teachers WHERE EmployeeNumber = N'DEMO-T001')
BEGIN
    INSERT INTO dbo.Teachers (EmployeeNumber, FirstName, LastName, Email)
    VALUES (N'DEMO-T001', N'Demo', N'Teacher', N'demo.teacher@example.invalid');
END;
SELECT @TeacherID = TeacherID FROM dbo.Teachers WHERE EmployeeNumber = N'DEMO-T001';

IF NOT EXISTS
(
    SELECT 1 FROM dbo.Terms
    WHERE AcademicYearID = @AcademicYearID AND TermNumber = 1
)
BEGIN
    INSERT INTO dbo.Terms (AcademicYearID, TermNumber, TermName, StartDate, EndDate)
    VALUES (@AcademicYearID, 1, N'Term 1', '2026-01-01', '2026-04-30');
END;
SELECT @TermID = TermID
FROM dbo.Terms WHERE AcademicYearID = @AcademicYearID AND TermNumber = 1;

IF NOT EXISTS
(
    SELECT 1 FROM dbo.ClassSubjectAssignments
    WHERE ClassID = @ClassID AND SubjectID = @SubjectID
      AND AcademicYearID = @AcademicYearID
)
BEGIN
    INSERT INTO dbo.ClassSubjectAssignments (ClassID, SubjectID, TeacherID, AcademicYearID)
    VALUES (@ClassID, @SubjectID, @TeacherID, @AcademicYearID);
END;
SELECT @AssignmentID = ClassSubjectAssignmentID
FROM dbo.ClassSubjectAssignments
WHERE ClassID = @ClassID AND SubjectID = @SubjectID
  AND AcademicYearID = @AcademicYearID;

IF NOT EXISTS
(
    SELECT 1 FROM dbo.Assessments
    WHERE ClassSubjectAssignmentID = @AssignmentID
      AND TermID = @TermID AND AssessmentName = N'DEMO Test 1'
)
BEGIN
    INSERT INTO dbo.Assessments
    (
        ClassSubjectAssignmentID, ClassID, AcademicYearID, TermID,
        AssessmentName, AssessmentType, MaxScore, WeightPercentage, AssessmentDate
    )
    VALUES
    (
        @AssignmentID, @ClassID, @AcademicYearID, @TermID,
        N'DEMO Test 1', N'Test', 50.00, 100.00, '2026-03-15'
    );
END;
SELECT @AssessmentID = AssessmentID
FROM dbo.Assessments
WHERE ClassSubjectAssignmentID = @AssignmentID
  AND TermID = @TermID AND AssessmentName = N'DEMO Test 1';

SELECT
    @AcademicYearID AS AcademicYearID,
    @ClassID AS ClassID,
    @SubjectID AS SubjectID,
    @TeacherID AS TeacherID,
    @TermID AS TermID,
    @AssignmentID AS ClassSubjectAssignmentID,
    @AssessmentID AS AssessmentID;