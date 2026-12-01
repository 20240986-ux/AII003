# AII003
AII003 Student Class Diagram Homework 20240986

## Student Class Diagram
This diagram represents the `Student` class structure and corresponds to the implementation in `student.py`.

```mermaid
classDiagram
    class Student {
        -String studentNo
        -String name
        -String dept
        -int term
        -double gpa
        -List~String~ courses
        +Student(studentNo, name, dept, term)
        +enrollCourse(courseCode) void
        +removeCourse(courseCode) void
        +setGpa(gpa) void
        +isHonor() boolean
        +printProfile() void
    }
```
## Test Cases

Each test method starts with a new `Student` instance whose course list is empty and whose GPA is `0.0`.

| ID | Scenario | Input / Steps | Expected Result | Actual Result | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-01** | Enroll in new courses | Call `enroll_course("CS101")` and `enroll_course("MATH201")`. | Both courses are added to `courses` (`len == 2`). | Added both courses; `len(courses) == 2`. | Pass |
| **TC-02** | Prevent duplicate enrollment | Call `enroll_course("CS101")` twice. | Duplicate entry is ignored and course appears once. | Duplicate ignored; kept single entry. | Pass |
| **TC-03** | Update GPA and verify Honor status (`>= 3.5`) | Call `set_gpa(3.57)` and `is_honor()`. | `gpa` becomes `3.57` and `is_honor()` returns `True`. | `gpa` set to `3.57`; returned `True`. | Pass |
| **TC-04** | Remove an enrolled course | Enroll in `"AI1003"`, then call `remove_course("AI1003")`. | `"AI1003"` is removed and `courses` becomes empty (`[]`). | Course removed; `courses == []`. | Pass |
| **TC-05** | Ignore removal of non-existent course | Call `remove_course("olmayan_ders")`. | Does not raise an error and keeps list unchanged. | No error raised; list remained empty. | Pass |
| **TC-06** | Verify Non-Honor status (`< 3.5`) | Call `set_gpa(2.80)` and `is_honor()`. | `is_honor()` returns `False`. | Returned `False`. | Pass |

All test methods passed.

## Run the Tests

Run this command from the repository folder:

```bash
pytest
