class person:
    def walk(self):
        print("A person is walking")
    def talk(self):
        print("They are talking in the class")    

class teacher(person):
    def teach(self):
        print("Teacher is taking class in the classroom")

class student(person):
    def study(self):
        print("Students are studying seriously in the class")


a= teacher()
a.teach()
a.walk()
a.talk()

b=student()
b.study()
b.talk()
b.walk()
