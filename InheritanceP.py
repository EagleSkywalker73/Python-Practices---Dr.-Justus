class Person:   #baseclass, parent class, Abstract
    def __init__(self, name, id, age, interests):
        self.name = name
        self.id = id
        self.age = age
        self.interests = interests
    def display():
        print(self.name)
        print(self.id)
        print(self.age)
        print(self.self.interests)

class Student(Person):
    def __init__(self, a, b, c, d, x, y, z):
        Person.__init__(self, a, b, c , d)
        self.major = x
        self.gpa = y
        self.minor = z
    def display(self, ss="", tt=""):
        Person.display()
        print(self.major)
        print(self.gpa)
        print(self.minor)



s1 = Student("Joe", 101, 18, "Music", "CS", 3.8, "Cybersecurity")
s1.display()
s1.display("USA")
s1.display("USA", "AR")

