import sys
class Student:
  def __init__(self, roll_number, student_name):
    roll_number = roll_number
    student_name = student_name

  def studentDetails(self, student_name, roll_number):
    print("My Name is ", student_name)
    print("My roll number is ", roll_number)

  def sysDetails(self):
    print(sys.version)

my_detail = Student(roll_number=171328, student_name="Shani Kumar Gupta")
my_detail.studentDetails("Shani Kumar Gupta", 45)
my_detail.sysDetails()