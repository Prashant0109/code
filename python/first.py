name = 'Prashant'
age = 22
price = 12

##print(type(name),type(age),type(price))

# name = input("your name");
# age = int(input("your age"));
# mark = float(input("your marks"));
# print("Name :",name);
# print("Age :", age);
# print("Mark :", mark);

# age = int(input(" your age :"));
# Name = input(" name :");

# if(age > 18):
#     print("your age if ",age);
# elif(age < 18 and age > 12):
#     print("your age eif",age);
# else:
#     print("not allow",age);


# list = [2,1,4,5]

# list.append(3);
# #list.sort();
# #list.reverse();
# list.insert(2,44);
# list.remove(44);
# list.pop(2);
# print(list)


#collection = {1,2,3,4,"Hello","cena","cena",2,3}

#print(len(collection));

# collection = set();

# collection.add(2);
# collection.add(1);
# collection.add(4);
# print(collection)
# collection.remove(2);
# print(collection)
# collection.remove(22);
# print(collection)


# counter = 0
# while counter <=5 :
#     print('hi')
# num = 55
# nums = [1,2,3,4,56,7,8,44,55]
# i =0
# while len(nums) > i:
#     if(nums[i] == num):
#         print('found on ',i)
#     #print(nums[i])
#     i +=1


# list = [1,3,4,6,8,95,4,3,22]
# list = ['apss','dfsdf','sss','ggg']

# for val in list :
#     print(val)

# tup = (22,33,44,2,44,21)
# for val in tup :
#     print(val)


# str = "sharan"
# for val in str :
#     print(val)

n = 5
fact = 1

# for j in range(1, n+1):
#     fact =fact * j

# print(fact)

# a = 7
# b =0
# sum =0

# while b <= a:
#     sum +=b
#     b+=1

# print(sum)

# def tableGen(no):
#     for i in range(1,11,1):
#         print(no*i)


# tableGen(3)

# def printhello(p):
#     print('Hello',p)

# printhello('aaa')


# def calcAvg():
#     no1 = int(input("no 1"))
#     no2 = int(input("no 2"))
#     no3 = int(input("no 3"))
#     s = ((no1+no2+no3) / 3)
#     print(s)

# calcAvg()


# list = ['a','b','c'];

# def prinfunc(par):
#     for i in par:
#         print(i,end=" ")


# prinfunc(list)

# def factfun(no):
#     fact = 1
#     for i in range(1, no+1):
#         fact *= i
#         print(fact)

# factfun(3)


# def modfunc(no):
#     if no % 2 ==0:
#         print("Event", no)
#     else:
#         print("odd", no)

# modfunc(2)
# modfunc(3)


# def recFunc(n):
#     if(0 == n):
#         return 
#     print(n)
#     recFunc(n-1)

# recFunc(4)

# f = open("demo.txt","r")
# data = f.read()
# print(data)
# f.close()

# with open("demo.txt","r") as f:
#     data = f.read()
#     print(data)

# class Student:
#     def __init__(self, name, age):
#         self.fname = name
#         self.age = age
#         #print("Student: ", self.fname,self.age)
    
#     @staticmethod
#     def welcome():
#         print("Hello")

# s1 = Student('a',22)
 
# s1.welcome()



# class Car :
#     def __init__(self):
#         self.acc = False
#         self.brk = False
#         self.clutch = False

#     def start(self):
#         self.clutch = True
#         self.brk = True
#         self.clutch = True
#         print("started")


# c1 = Car()
# c1.start()
        

# class Acc:
#     def __init__(self,name,bal):
#         self.name = name
#         self.bal = bal

#     def debit(self,amount):
#         self.bal = self.bal -amount

#     def credit(self, amount):
#         self.bal = self.bal +amount

#     def getBalance(self):
#         return self.bal


# u1 = Acc('a',100)
# print(u1.name,u1.bal)

# u1.credit(1000)
# print("Balance :",u1.getBalance())

# u1.debit(500)
# print("Balance :",u1.getBalance())


# class Student:
#     def __init__(self,name):
#         self.name = name


# s1 = Student('aaa')
# print(s1.name)
# del s1
# print(s1.name)

# class Acc:
#     def __init__(self,name,pwd):
#         self.name = name
#         self.__pwd = pwd

#     def check(self):
#         print("pwd", self.__pwd)
    
#     def __hello(self):
#         print("Hello")

# s1 = Acc('a','sssss')

# s1.__hello()


class Car:

    def __init__(self,type):
        self.type = self
        print('type',self.type)

    @staticmethod
    def start():   
        print('start')

    @staticmethod
    def stop():   
        print('stop')

class Toyota(Car):
    def __init__(self, name):
        self.brand = name

class Fortuner(Toyota):
    def __init__(self, type):
        self.type = type
         
class Bike(Car):
    def bikeName(self,name,type):
        print("Bike", name)
        super().__init__(type)




 

m1 = Bike('Ather','electric')
m1.bikeName()