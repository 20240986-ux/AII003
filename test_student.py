import pytest
from python import Student


def test_student_enrollment_and_gpa():
student = Student(student_no="S1042", name="Alex", dept="CS", term=1)

student.enroll_course("CS101")
student.enroll_course("MATH201")
# Aynı ders tekrar eklendiğinde listede çoğalmamalı
student.enroll_course("CS101")

assert len(student.courses) == 2
assert "CS101" in student.courses
assert "MATH201" in student.courses

student.set_gpa(3.57)
assert student.gpa == pytest.approx(3.57, abs=0.01)
assert student.is_honor() is True


def test_student_remove_course_and_non_honor():
student = Student(student_no="S1043", name="Mia", dept="AI", term=2)
student.enroll_course("AI1003")
student.remove_course("AI1003")
student.remove_course(" olmayan_ders ") # Olmayan derste hata vermemeli

assert student.courses == []

student.set_gpa(2.80)
assert student.is_honor() is False
