class person:
    def __init__(self, n, c):  # CONSTRUCTOR

        print("hey i am a person")
        self.name = n
        self.occ = c

    def info(self):
        print(f"{self.name} is a {self.occ}")


a = person("aman", "teacher")
b = person("aklesh", "developer")
a.info()
b.info()
