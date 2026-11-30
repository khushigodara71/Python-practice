# name = input("what's your name?")

# name = name.strip() #removes extra white space in left and right of the string

# name = name.capitalize()  #capitalize frist letter of string

# name = name.title() #capitalize first letter of each word in string

# name = name.strip().title() #chaining the functions together so that we do not have to write each functions in a new line

# name = input("what's your name?").strip().title() #reduces number of lines even further

# first, last = name.split(" ")#splits the string by " " space in between into two parts that is first and last name
# print(f"hello, {name}")
# print(f"Hello, {first} {last}")
# print(f"Hello, {first}")


def Hello(to = "world"):
    print("Hello,", to)

name = input("what's your name?")
Hello(to = name)

