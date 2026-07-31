from models.students_model import Students
from utils.connection import db_session


class StudentsService:
    def __init__(self, session):
        self.session = session

    def create_student(self, firstName, lastName, email):
        new_student = Students(first_name=firstName, last_name=lastName, email=email)
        self.session.add(new_student)
        self.session.commit()

        return new_student

    def get_all_students(self):
        all_students = self.session.query(Students).all()
        return all_students
    
    def get_student_by_id(self, student_id):
        return self.session.query(Students).filter_by(id=student_id).first()
    

    def update_student(self, student_id, first_name=None, last_name=None, email=None):
        found_student = self.get_student_by_id(student_id)
        if not found_student:
            print("Student was not found")
        if first_name:
            found_student.first_name = first_name
        if last_name:
            found_student.last_name = last_name
        if email:
            found_student.email = email
        self.session.commit()
        return found_student

    def delete_student(self, student_id):
        found_student = self.get_student_by_id(student_id)
        if not found_student:
            return f"Student with id {student_id} has been deleted"

        self.session.delete(found_student)
        self.session.commit()

    def __str__(self):
        pass

if __name__ =="__main__":
    #creating an instances based on the class     
     students_service = StudentsService(session=db_session)

     """
     #creating the student
     new_student = students_service.create_student("Edith", "Oppong", "edithoppong9@gmail.com")
     new_student1 = students_service.create_student("Vera", "Asante", "veraasante15@gmail.com")

     #getting all student
     students_service.get_all_students()

     #getting student by id 
     student = students_service.get_student_by_id("119182c7-50d7-4ce0-8986-15d5a4ee8968")
     print(student)

     #updating student 
     students_to_update = students_service.update_student(
     student_id="119182c7-50d7-4ce0-8986-15d5a4ee8968",
     email="veraasante@yahoo.com"
     )

     print(students_to_update)
     """

     #deleting student
     result = students_service.delete_student("119182c7-50d7-4ce0-8986-15d5a4ee8968")
     students_service.get_all_students()
