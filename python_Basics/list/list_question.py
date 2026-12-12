# remove repeted item from list
list = [5, 1, "code and debug", 56.32, 5, 5, "anirudh", 1, 1, "anirudh"]
result = []
for item in list:
    if item not in result:
        result.append(item)
print(result)
