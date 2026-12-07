i = 0
while i <3:
    print("meow")
    i = i + 1

for i in range(3):
    print("meow")

print("meow\n"*3 , end = "")

while True:
    n = int(input("number = "))
    if n > 0:
        break

for i in range(n):
    print("meow")

def main():
    number = get_number()
    meow(number)

def get_number():
    while True:
        n = int(input("number = "))
        if n > 0:
            break
    return n

def meow(n):
    for _ in range(n):
        print("meow")

main()

students = ["Harry", "Hermione", "Ron"]

# for student in students:
#     print(student)
for i in range(len(students)):
    print(i+1, students[i])

students = {
    "Harry":"Gryffindor",
    "Hermione":"Gryffindor",
    "Ron":"Gryffindor",
    "Draco":"Slytherin"
}
# print(students["Hermione"])
# print(students["Harry"])
# print(students["Ron"])
# print(students["Draco"])
for student in students:
    print(student, students[student], sep = ", ")

students = [
    {"name":"Hermione", "house":"Gryffindor", "patronus":"Otter"},
    {"name":"Harry", "house":"Gryffindor", "patronus":"Stag"},
    {"name":"Ron", "house":"Gryffindor", "patronus":"Jack Russell Terrier"},
    {"name":"Draco","house":"Slytherin", "patronus":None}
]
for student in students:
    print(students["name"], students["house"], students["patronus"], sep = ", ")
def main():
    print_square(3)

def print_square(size):
    for i in range(size):   # this is first loop for printing 3 ###. after this we have to move to next line so we need to add a new loop
        for j in range(size):   # this is the second loop for an individual brick inn a row like #, #, #
            print('#', end = "").   #this is for printing the individual brick
        print() # this is empty and part of first loop because after printing each row we need to move to next ine and this is done by print()

def print_square(size):
    for i in range(size):
        print("#" * size)

main()

