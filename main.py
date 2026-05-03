class Classmate:
    def __init__(self, name, section, subject):
        self.name = name
        self.section = section
        self.subject = subject

    def introduce(self):
        print("I am " + self.name + " from " + self.section + ". I like " + self.subject)

classmates = []

for i in range(5):
    name = input("Name: ")
    section = input("Section: ")
    subject = input("Subject: ")
    
    person = Classmate(name, section, subject)
    classmates.append(person)
    person.introduce()

for x in classmates:
    x.introduce()