import pytest

# Eğer Student sınıfı python.py içindeyse:
# from python import Student


def test_student_gpa_and_enrollment():
student = Student(student_no="S1042", name="Alex", dept="CS", term=1)
student.enroll_course("CS101")
student.enroll_course("MATH201")
student.set_gpa(3.57)

assert len(student.courses) == 2
assert student.gpa == pytest.approx(3.57, abs=0.01)
