# scores = [12,15,18]
# scores_doubles = []

# for i in scores :
#     scores_doubles.append(i * 2)

# print(scores_doubles)

# scores = [12,15,18]
# scores_doubles = [i * 2 for i in scores]
# print(scores_doubles)


# names = ["ali","reza","hasan"]
# uppered_names = [name.upper() for name in names if name == "hasan" ]
# print(uppered_names)

# def add (a,b) :
#     return a + b

# res = add(2,3)
# print(res)

# add = lambda a,b : a + b
# res = add(2,3)
# print(res)


# try :
#     number = int(input("Enter Your Number :"))
#     print(10 / number)
# except ZeroDivisionError :
#     print("Zero Division Error")
# except ValueError :
#     print("Value Error")
# except :
#     print("naaaaaaaaaaaa")


# try :
#     b=int(input("Enter you Number :"))
#     print(10 / b)
# except:
#     while True :
#         print("naaaaaaaaa")      


# try :
#     number = int(input("Enter Your Number :"))
#     print(10 / number)
# except Exception as error:
#     print(error)
# else :
#     print("okkkkkkkkkkkkkkkkkkkkkkkk")
# finally :
#     print("ejraaaaa misheh ....")


# def divide(a,b) :
#     if b == 0 :
#         raise ZeroDivisionError("makhraj nabayad sefr bashad ...")
#     return a / b

# res = divide(10,0)
# print(res)



# import calculator as c 
# from calculator import minus  as m, add as a

# print(a(1,2))
# print(m(1,2))


# import math

# # print(math.sqrt(25))
# # print(math.factorial(5)) # 5 * 4 * 3 * 2 * 1
# # print(math.gcd(24,36))
# # print(math.pi)
# # print(math.ceil(3.1))
# # print(math.floor(3.7))
# # print(math.log(2))
# # print(math.log10(2))
# # print(math.pow(2,3))
# # 2 ** 3

# import random

# score = random.randint(1,20)
# print(score)

# users = ["ali","reza","hasan"]
# winner = random.choice(users)
# random.shuffle(users)
# print(winner)

# import os

# print(os.getcwd())
# print(os.getpid())

# if not os.path.exists("Reports") :
#     os.mkdir("Reports")


#Import os module
# import os

#Print current working directory
# print("Current directory:" , os.getcwd())

# #Create a new directory
# os.mkdir("mydir")

#Print current working directory
# print("Current directory:" , os.getcwd())

#Change current working directory
# os.chdir("e6")

# #Print current working directory
# print("Current directory now:" , os.getcwd())


# os.rmdir("Reports")

# print(os.path.getsize("main.py"))


from datetime import datetime

now = datetime.now()
print(now.strftime("%Y - %m -- %d &&&&&&&&&&& %M  ::: %H"))