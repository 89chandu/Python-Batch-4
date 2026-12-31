# Aggregation :
# Aggregation ka matlb hai ,
# ek class ke andar dusre class ke object ko use krna

# lekin dono , objects independently exist kr skte hai

# issme bhi : Has - A Relationship

class Teacher:

    def __init__(self,name):
        self.name = name

    def show_teacher(self):
        print("Teacher name:",self.name)  

class Department:

    def __init__(self,name , teacher):
        self.name = name
        self.teacher = teacher

    def show_department(self):
        print("Department :",self.name)
        self.teacher.show_teacher()


teacher1 = Teacher("Rahul")

department1 = Department("Computer Science ",teacher1)

department1.show_department()

        