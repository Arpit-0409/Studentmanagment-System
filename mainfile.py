class Student:
    students = []

    def __init__(self,roll_no,name,age,grade):
        self.roll_no = roll_no
        self.name = name
        self.age = age
        self.grade = grade





    def add_student(self):

        Student.students.append({self.roll_no: {"name":self.name,"age":self.age,"grade":self.grade}})
        print("Student added successfully")

    @classmethod
    def view_students(cls):
        for student in cls.students:
            for key ,val in student.items():
             print(f"[Roll_no:{key}] = {val}")
    @classmethod
    def search_student(cls,roll_no):
        flag = False
        for student in cls.students:
            for key ,val in student.items():
                if key == roll_no:
                    flag = True
                    print(f"roll_no:{key}")
                    print(f"Student_detail = {val}")
        print("Roll_no is incorrect") if flag ==False else print("Student Found")

    @classmethod
    def update_student(cls,roll_no):
        flag = False
        for student in cls.students:
            for key,val in student.items():
                if key == roll_no:
                    flag = True
                    print("What you want to change")


                    print("1/name,2/age,3/grade")
                    choice = int(input("Enter choice(1,2,3):"))

                    match choice:

                        case 1:
                                val["name"] = input("Enter new name:")
                                print("Succesfully update new name")
                                return

                        case 2:
                                val["age"] = int(input("Enter new age:"))
                                print("Succesfully update new age")
                                return

                        case 3:
                                val["grade"] = input("Enter new grade:")
                                print("Succesfully update new grade")
                                return


                        case _:
                                print("Invalid choice!")
        print("Roll_no is incorrect") if flag == False else print()


    @classmethod
    def delete_student(cls,roll_no):
        flag = False
        for student in cls.students:
            for key ,val in student.items():
                if key == roll_no:
                    flag = True
                    cls.students.remove(student)
                    print(f" roll_no:{key} has been removed from list!")
                    break





        print("Roll_no is incorrect") if flag == False else print()



def main():
    while True:
        print("---------MENU--------")
        print("1/ Add Student")
        print("2/ View All Students")
        print("3/ Search Student")
        print("4/ Update Student")
        print("5/ Delete Student")
        print("6/ Exit")

        option = int(input("Enter from above option:"))

        match option:
            case 1:
                roll = int(input("Enter roll no:"))
                name = input("Enter name:")
                age = int(input("Enter age:"))
                grade = input("Enter grade")
                s = Student(roll,name , age , grade)
                s.add_student()


            case 2:
                Student.view_students()


            case 3:
                roll = int(input("Enter roll no to search:"))
                Student.search_student(roll)


            case 4:
                roll = int(input("Enter roll no to update:"))
                Student.update_student(roll)

            case 5:
                roll = int(input("Enter roll no to delete student from list:"))
                Student.delete_student(roll)

            case 6:
                print("Thanks!")
                break
            case _:
                print("Invalid choice!")




if __name__ == "__main__":
    main()









