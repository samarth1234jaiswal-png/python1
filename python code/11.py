class employee:

    def get_data(self):
        self.emp_name=input("Name: ")
        self.emp_age=input("Age: ")
        self.emp_city=input("City: ")

class emp_derived(employee):

    def __init__(self):
        self.get_data()
        print(self.emp_name,self.emp_age,self.emp_city)

obj=emp_derived()