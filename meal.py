def main():
    t = input("what's Time? ")
    convert(t)
    if 7 <= convert(t) <= 8:
        print("breakfast time")
    elif 12 <= convert(t) <= 13:
        print("lunch time")
    elif 18 <= convert(t) <= 19:
        print("dinner time")


def convert(time):
    hours, minutes = time.split(":")
    hours = float(hours)
    minutes = float(minutes)
    return hours + minutes/60

if __name__ == "__main__":
    main()
