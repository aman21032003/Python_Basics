class person:  # class
    name = "aman"
    occupation = "software developer"

    def info(self):
        print(f"{self.name} is a {self.occupation}")


a = person()  # object
b = person()  # object
b.info()
a.info()
