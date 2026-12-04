x = input("answer to great question")

x = x.lower().strip()

match x:
    case "42" | "forty two" | "forty-two":
        print("Yes")
    case _:
        print("no")
