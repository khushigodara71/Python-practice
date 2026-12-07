def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    if not s[0:2].isalpha():
        return False

    if not 2 <= len(s) <= 6:
        return False

    if not s.isalnum():
        return False

    for i in range(len(s)):
        # if s[:i].isalpha() and s[i+1:].isdecimal() and s[i+1] != "0":
        #     break
        # return True
        if s[i].isdecimal():
            if s[i]=="0":
                return False
            if not s[i:].isdecimal():
                return False
            break
    return True



main()
