class area:

    def find_area(self,a,b=None):

        if b==None:
            print("Area of square:",a*a)
        else:
            print("Area of rectangle:",a*b)

obj=area()

obj.find_area(5)
obj.find_area(5,6)