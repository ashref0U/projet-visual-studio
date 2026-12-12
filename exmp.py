ch=3
print(ch)
classe="3A9"
print(f"classe: {classe}")

if ch==3:
    print("the value of ch is 3")
else:
    print("the value of ch is not 3")
print("test")

if classe.startswith("3"):
    print("the class start with 3")
class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def greet(self):
        print(f"hello my name is {self.name} and iam {self.age} years old.")
P1 = Person("alice",30)
P1.greet()
class Student(Person):
     def __init__(self,name,age):
         super().__init__(name,age)
         self.student_id = student_id
def greet(self):
    print(f"hello my name is {self.name} and iam {self.age} years old and my student 10 is {self.student_id}.")
