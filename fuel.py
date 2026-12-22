def get_frac():
    while True:
        try:
            fraction = input("fraction:")
            x, y = fraction.split("/")
            x = int(x)
            y = int(y)
            if x>y or x<0 or y<0:
                pass
            else:
                return round(x/y*100)
        except ValueError:
            pass
        except ZeroDivisionError:
            pass


def main():
    percent = get_frac()
    if percent >= 99:
        print("F")
    elif percent <= 1:
        print("E")
    else:
        print(f"{percent}%")

main()


