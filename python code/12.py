class university:

    def __init__(self,name,year,city):
        self.name=name
        self.year=year
        self.city=city

class professor(university):

    def __init__(self,name,year,city,designation):
        super().__init__(name,year,city)
        self.designation=designation

    def display(self):
        print(self.name,self.year,self.city,self.designation)

p=professor("ABC University",2000,"Surat","Professor")
p.display()