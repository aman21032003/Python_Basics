class employee:
    def __init__(self, name, id):
        self.name = name
        self.id = id

    def showdetails(self):
        print(f"the name of employee with id {self.id} is {self.name}")


e1 = employee("aman", 101)  # inheritance

e1.showdetails()
e2 = employee("aklesh", 102)
e2.showdetails()
