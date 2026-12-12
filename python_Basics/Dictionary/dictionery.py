dic = {
    "name": "Aman",
    "age": 24,
    1: 10,
    2: [1, 2, 3],
}
for key in dic.keys():
    print(f"the value correspondin to {key} is {dic[key]}")
print(dic)
print(dic["name"])
# print(dic["gupta"])#givers error if elementis not present
print(dic.get("gupta"))  # gives none
print(dic.keys())  # gives keys
print(dic.values())  # gives values
