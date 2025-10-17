class Person:
    def __init__(self, name):
        self.name = name

    def introduce(self):
        return f"Hello, I'm {self.name}."

class Teacher(Person):
    def __init__(self, name, subject):
        super().__init__(name)
        self.subject = subject

    def introduce(self):
        return f"I'm {self.name}, and I teach {self.subject}."

class Student(Person):
    def __init__(self, name, grade_level):
        super().__init__(name)
        self.grade_level = grade_level

    def introduce(self):
        return f"I'm {self.name}, and I'm in grade {self.grade_level}."

class School:
    def __init__(self, name):
        self.name = name
        self.personnel = []

    def add_person(self, person_object):
        self.personnel.append(person_object)
        print(f"-> Added {person_object.name} to the school.")

    def list_all_personnel(self):
        print(f"\n--- {self.name} Personnel Listing ---")
        for person in self.personnel:
            print(f"- {person.introduce()}")
        print("------------------------------------------")


print("--- DEMO: School Hierarchy ---")
math_teacher = Teacher("Ms. Eleanor Vance", "Advanced Calculus")
art_student = Student("Leo Martinez", 11)
history_student = Student("Priya Sharma", 9)

northwood = School("Northwood Academy")

northwood.add_person(math_teacher)
northwood.add_person(art_student)
northwood.add_person(history_student)

northwood.list_all_personnel()

'''
Answer to questions:
1. Inheritance
2. Composition
3. I would build a Club class that holds a list of Person objects.
'''