AmountDue = 50

while AmountDue > 0:
    print("Amount Due:", AmountDue)
    insert_coin = int(input("insert coin:"))
    if insert_coin == 25:
        AmountDue = AmountDue - 25
    elif insert_coin == 10:
        AmountDue = AmountDue - 10
    elif insert_coin == 5:
        AmountDue = AmountDue - 5
    else:
        print("amount due: ", AmountDue)
print("Change Owed:", -AmountDue)
