# import cowsay as cw

# cw.cow("hello python 360 ...")

# name = "mohammad"
# family = "behnam"
# age = 26

# print("my name is %s , %s , %s" % (name,family,26))


# name = "mohammad"
# family = "behnam"
# age = 26

# print("my name is {0} , {1} , {2}".format(name,family,age))


# txt = f"my name is {name} , {family} , {age}"

# name = "mohammad"
# family = "behnam"
# age = 26


# print(txt)


# txt_sms = "slam {0} {1}"

# name = "mohammad"
# family = "behnam"

# print(txt_sms.format(name,family))


# t-string

# from string import Template

# sms = Template("hi $name , $family , $age")
# print(sms.safe_substitute(name = "mohammad" , family = "behnam",age = 26))



# name = "mohammad"
# family = "behnam"

# txt = f"{name=} , {family=}"
# print(txt)

# name = "ali"
# family = "behnam"

# txt = f"{name if len(name) > 5 else "salam"} , {family}"
# print(txt)


# name = r"mohammad \nazari"
# print(name)


# name = "mohammad"
# print(f"|{name :^20}|")

# |    mohammad     |     behnam     |     age      |

# name = "Yara"
# family = "Wahbi"
# age = 19
# print(f"|{name :<5}|{family :<5}|{age :>5} ")


# first_name = "علی اصغر"
# last_name = "نصیری پور"
# age = 22

# print(f"{first_name}     |     {last_name}     |     {age}")


# name = "لعیا"
# family = "جمشیدی"
# age = 24

# print(f"|{name:^10}|{family:^12}|{age:^6}|")

# name = "mohammad"
# family = "behnam"
# age = 26

# print(f"{name : d} | {family : d} | {age : d}")



# items = [
#     ("latte",26_000),
#     ("Espersso",31_000),
#     ("Cake",50_000),
# ]

# print(f'{"Item" : <12}{"Price":>10}')
# print("-" * 22)
# for name,price in items :
#     print(f"{name :<12}|{price:>10}")


# print(f"{ 42777 :08d}")
# # AE-
# number = 1
# print(f"AE - {number :05d}")

# x = 2.239132
# print(f"{x :.2f}")


name = "Yara"
family = "Wahbi"
age = 19
print(f"|{name :<5}|{family :^10}|{age :>5} ")

# yara     Wahbi



print("|"*10)