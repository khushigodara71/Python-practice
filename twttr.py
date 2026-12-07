fulltext = input("input: ")

Output = ""

for l in fulltext:
    if l == "a" or l == "e" or l == "i" or l == "o" or l == "u" or l == "A" or l == "E" or l == "I" or l == "O" or l == "U":
        Output = Output
    else:
        Output = Output + l

print("Output: ",  Output)
