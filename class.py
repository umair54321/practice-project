# class calculator:
#     def sum(self,a,b):
#         return a+b
#     def multiply(self,a,b):
#         return a*b
#     def divide(self,a,b):
#         return a/b
#     def subtract(self,a,b):
#         return a-b  
# calc = calculator()
# print(calc.sum(5,6))
# print(calc.multiply(5,6))
# print(calc.divide(5,6)) 
# print(calc.subtract(5,6))

# class Student:

#     @staticmethod   
#     def college():
#         print("ABC College")
#     def __init__(self,name,marks):
#         self.name = name
#         self.marks = marks
#     def get_avg(self):
#         sum = 0
#         for val in self.marks:
#             sum+=val
#         print("hi",self.name,"your avg score is:",sum/3)

# s1 = Student("Umair",[78,45,65])
# print(s1.name)
# s1.get_avg()
# s1.college()


class Recipie:
    def __init__(self,dish,items,time):
        self.dish = dish
        self.items = items
        self.time = time
    
    def content(self):
        print("The "+self.dish + " has " +str(self.items)+ \
              " and takes "+str(self.time) + " min to prepare")
        
pizza = Recipie("Pizza",["cheese","bread","tomato"],45)
pizza.content()
           