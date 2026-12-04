x = int(input("value of x = "))
y = int(input("value of y = "))

if x < y:
    print("x is less than y")
if x > y:
    print("x is greater than y")
if x == y:
    print("x is equal to y")


x = int(input(" x = "))

if x % 2 == 0:
    print("Even")
else:
    print("Odd") 

def main():
    x = int(input("x = "))
    if is_even(x):
        print("Even")
    else:
        print("Odd")

def is_even(n):
    if n % 2 == 0:
        return True
    else:
        return False

main()

name = input("name = ")

if name == "Harry" or name == "Hermione" or name == "Ron":
    print("Gryffindor")
elif name == "Draco":
    print("Slytherin")
else:
    print("Who?")

name = input("name = ")

match name:           # used for pattern matching
    case "Harry" | "Hermione" | "Ron":
        print("Gryffindor")
    case "Draco":
        print("Slytherin")
    case _:             # this is a response for every thing that is not in any above cases
        print("who?")