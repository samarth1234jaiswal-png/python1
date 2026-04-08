class parent:

    def show(self):
        print("Parent method")

class child(parent):

    def show(self):
        print("Child method")

c=child()
c.show()