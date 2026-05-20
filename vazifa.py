import os
os.system("cls")

# 1.m

# class Avto:
#     def __init__(self,n,r,s,p,t):
#         self.nomi = n
#         self.rangi = r
#         self.narxi = s
#         self.probeg = p
#         self.tezligi = t

#     def update_probeg(self,probeg):
#         self.probeg = probeg
    
#     def update_narx(self,narx):
#         self.narxi = narx
    
# a = Avto("Mers","Qora",300000,10000,300)
# print(a.narxi)

# a.update_narx(250000)
# print(a.narxi)

# print(a.probeg)
# a.update_probeg(5000)
# print(a.probeg)


# # 2.m

# class Restoran:
#     def __init__(self,v,m):
#         self.Ish_vaqti = v
#         self.manyu = m

#     def add_food(self,ovqat):
#         self.manyu.append(ovqat)
    
#     def get_work_time(self):
#         return self.Ish_vaqti
    
# res = Restoran("08:00 - 23-00",["Osh","Sho'rva"])
# print(res.manyu)

# res.add_food("Lag'mon")
# print(res.manyu)

# print(res.get_work_time())
        

# 3-m

# class User:
#     def __init__(self,n,u):
#         self.name = n
#         self.username = u
#         self.followers = ["Ali_004"]
#         self.following = []
    
#     def follow(self,name):
#         self.following.append(name)

#     def unfollow(self,name):
#         if name in self.following:
#             self.following.remove(name)
    
#     def remove_follower(self,user):
#         if user in self.followers:
#             self.followers.remove(user)

# a = User("Ali","ALisher.2@2")
# a.follow("Vali_02")
# a.follow("Hasan_09")

# print(a.following)
# a.unfollow("Hasan_09")
# print(a.following)

# print(a.followers)
# a.remove_follower("Ali_004")
# print(a.followers)



# 4.m

# class Phone:
#     def __init__(self,b,m,n,y):
#         self.brand = b
#         self.model = m
#         self.narx = n
#         self.yil = y

#     def update_price(self,narx):
#         self.narx = narx

#     def show_info(self):
#         print(f"{self.brand} {self.model} {self.narx} {self.yil}")
        
# a = Phone("Iphone","17 air",1700,2026)
# a.show_info()
# a.update_price(2000)
# a.show_info()


# 5-m

# class Employee:
#     def __init__(self,i,f,s,l,m):
#         self.ismi = i
#         self.familiya = f
#         self.ishga_joylashgan_sana = s
#         self.lavozim = l
#         self.maoshi = m
#         self.bonus = 0

#     def set_bonus(self):
#         if self.maoshi <10000000:
#             self.bonus= self.maoshi*25/100

#             return f"{self.maoshi} {self.bonus}"

# a = Employee("Doston","Ubaydullayev","01.01.2027","Kiberxavfsizlik",9000000)
# print(a.set_bonus())














        
    