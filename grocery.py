items = []

while True:
    try:
        items.append(input().lower())      # blank 1
    except EOFError:
        break


upper_items = []
for item in items:
    upper_items.append(item.upper())         # blank 2, blank 3

# count each unique item, in alphabetical order:
for item in sorted(set(upper_items)):       # blank 4
    print(upper_items.count(item), item)   # blank 5


