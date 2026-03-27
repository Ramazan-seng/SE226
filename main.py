users = {}

print("Enter number of users: ")
userCount = int(input())

for i in range(userCount):
    username = input("\nEnter username: ")
    itemCount = int(input("How many items? "))

    items = []

    for j in range(itemCount):
        item = input(f"Item {j + 1}: ")
        items.append(item)

    users[username] = items

print("USER DATA:")
for username, items in users.items():
    print(username, " -> ", items)

itemCounts = {}
allItems = set()

for items in users.values():
    uniqueItems = set(items)

    for item in uniqueItems:
        allItems.add(item)

        if item in itemCounts:
            itemCounts[item] += 1
        else:
            itemCounts[item] = 1

print("COMMON ITEMS:")
for item in allItems:
    if itemCounts[item] > 1:
        print(item)

print("UNIQUE ITEMS:")
for item in allItems:
    if itemCounts[item] == 1:
        print(item)

print("MOST POPULAR ITEM:")
maxCount = max(itemCounts.values())

for item in allItems:
    if itemCounts[item] == maxCount:
        print(item)