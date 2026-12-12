# split  converting string To list
s = "Aman Gupta hello world"
words = s.split()  # giver the list seperated by space from string
print(words)
print(len(words))
# join   converting  list to string not work on number
list = ["Amna", "Gupta", "hello", "world"]
str = " ".join(list)  # joins by space
print(str)
print(len(str))
print(type(str))
# question
# reverse the sentence
str = "python is good"
words = str.split()
words = words[::-1]  # reverse
result = " ".join(words)
print(result)
# print capitalized sentence
string = "python is good"
words = string.split()
result = " ".join(i.capitalize() for i in words)
print(result)
