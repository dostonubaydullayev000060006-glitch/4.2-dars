import os
os.system("cls")

# 1.m

# class Animal:
#     def __init__(self,n):
#         self.name = n
    
# class Dog(Animal):
#     def sound(self):
#         print("Woof")
# d1 = Dog("Rex")
# d1.sound()


# 2.m

# class Transport:
#     def __init__(self,m,y):
#         self.model = m
#         self.year = y
    
# class Car(Transport):
#     def __init__(self, m, y,c):
#         super().__init__(m, y)
#         self.color = c
#     def info(self):
#         print(f"{self.model} {self.year} {self.color}")

# a = Car("Mers",2026,"qora")
# a.info()



# 3.m

# class Person:
#     def __init__(self,n,a):
#         self.name = n 
#         self.age = a

# class Student(Person):
#     def __init__(self, n, a,g):
#         super().__init__(n, a)
#         self.grade = g

#     def info(self):
#         print(f"{self.name} {self.age} {self.grade}")
        
# a = Student("Doston" , 20, 5)
# a.info()


# 4.m

# class Building:
#     def __init__(self,a):
#         self.address = a
    
# class School(Building):
#     def __init__(self, a,s):
#         super().__init__(a)
#         self.student_count = s
#     def info(self):
#         print(f"{self.address} {self.student_count}")

# a = School("Namangan",30)
# a.info()


# 5.m

# class Device:
#     def __init__(self,b):
#         self.brand = b 

# class Phone(Device):
#     def __init__(self, b,r):
#         super().__init__(b)
#         self.ram = r
    
#     def info(self):
#         print(f"{self.brand} {self.ram}")

# a = Phone("Iphone",12)
# a.info()


# 6.m

# class Food:
#     def __init__(self,n):
#         self.name = n 
    
# class Fruit(Food):
#     def __init__(self, n,v):
#         super().__init__(n)
#         self.vitamin = v
#     def info(self):
#         print(f"{self.name} {self.vitamin}")

# a = Fruit("Lavash","C vitamin")
# a.info()


# 7.m

# class Worker:
#     def __init__(self,f,s):
#         self.full_name = f
#         self.salary = s

# class Programmer(Worker):
#     def __init__(self, f, s,l):
#         super().__init__(f, s)
#         self.language = l

#     def info(self):
#         print(f"{self.full_name} {self.salary} {self.language}")

# a = Programmer("Doston",30000000,"Pyton")
# s = Programmer("Vali Sobirov", 12000000, "Java")
# d = Programmer("Hasan Jo'rayev", 10000000, "JavaScript")

# a.info()
# s.info()
# d.info()


# 8.m

# class Vehicle:
#     def __init__(self,b,s):
#         self.brand = b
#         self.speed = s
    
# class Bike(Vehicle):
#     def __init__(self, b, s,v):
#         super().__init__(b, s)
#         self.vazn = v 
#     def info(self):
#         print(f"{self.brand} {self.speed} {self.vazn}")

# bikes = [
#     Bike("Honda", 15, 10),
#     Bike("Road", 20, 15),
#     Bike("Electric", 35, 20)
# ]

# for i in bikes:
#     i.info()


# 9.m

# class Employee:
#     def __init__(self,n,p):
#         self.name = n
#         self.position = p
    
# class Manager(Employee):
#     def __init__(self, n, p,t):
#         super().__init__(n, p)
#         self.team_size = t
    
#     def info(self):
#         print(f"{self.name} {self.position} {self.team_size}")

# a = Manager("Ali","Manager",10)
# a.info()
        

# 10.m

# class Product:
#     def __init__(self,t,p):
#         self.title = t
#         self.price = p
    
# class Laptop(Product):
#     def __init__(self, t, p,c):
#         super().__init__(t, p)
#         self.cpu_model = c
# laptops = [
#     Laptop("HP", 800, "Intel i5"),
#     Laptop("Dell", 1200, "Intel i7"),
#     Laptop("Lenovo", 1000, "Ryzen 5")
# ]

# a = laptops[0]

# for i in laptops:
#     if i.price > a.price:
#         a = i
# print(a.title,a.price,a.cpu_model)