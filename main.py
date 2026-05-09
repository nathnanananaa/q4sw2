import document, display


class Classmate:
    def __init__(self, name, section, favorite_subject):
        self.name = name
        self.section = section
        self.favorite_subject = favorite_subject

    def introduce(self):
        print(f"Hi! I am {self.name} from {self.section}. "
              f"My favorite subject is {self.favorite_subject}.")


classmate1 = Classmate("Jake", "Topaz", "Math")
classmate2 = Classmate("Fil", "Topaz", "Science")
classmate3 = Classmate("Martina", "Topaz", "Math")
classmate4 = Classmate("Audrey", "Topaz", "SS")
classmate5 = Classmate("Mary", "Topaz", "SS")

# keeps the classmates in a list
classmates = [classmate1, classmate2, classmate3, classmate4, classmate5]

# displays the list
print("=== CLASSMATE LIST ===\n")

for student in classmates:
    student.introduce()

# lets user add new classmates
print("\n=== ADD A NEW CLASSMATE ===")

new_name = input("Enter classmate name: ")
new_section = input("Enter section: ")
new_subject = input("Enter favorite subject: ")

new_classmate = Classmate(new_name, new_section, new_subject)

# adds new classmate
classmates.append(new_classmate)

# shows the updated list of classmates
print("\n=== UPDATED CLASSMATE LIST ===\n")

for student in classmates:
    student.introduce()