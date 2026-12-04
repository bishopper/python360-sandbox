# := walrus

# text = "   man sdsdssdsdsdsdbehnam hastam   "
# clean_text = text.strip()

# if len(clean_text) > 10 :
#     print(f"size matn man {len(clean_text)}")
    
# print(len(text.strip()))
# if (length := len(text.strip())) > 22 :
#     print(f"len man {length} ast")

# while (command := input("Enter Your Command : (Exit == khoroj) : ")) != "exit" :
#     print(f"{command}")
    
# list1 = [10,20,30]
# list2 = [10,20,30]
# list3 = list1

# print(list1 == list2)
# print(list1 is not list2)
# print("------------------")
# print(list1 == list3)
# print(list1 is list3)


# text = "ali reza hastam"
# print("reza" not in text)

# for i in [1,2,3] :
#     print(i)


# num = 6
# x = None

# if num > 5 :
#     x = "WEEKEND!"
# else :
#     x =  "Workday"

# x = "WEEKEND!" if num > 5 else "Workday"

# print(x)

num = 6
# x = None

# if num == 5 :
#     x = "Fri"
# else :
#     if num == 6 :
#         x = "Sat"
#     else :
#         if num == 7 :
#             x = "Sun"
#         else : 
#              x = "weekday"

# x = "Fri" if num == 5 else "Sat" if num == 6 else "Sun" if num == 7 else "weekday"

# print(x)

# برسی Filter ، All و Any در زبان Python
# برسی Map
# برسی Sorted , Min , Max , Reversed در زبان Python
# برسی Len , Abs , Sum و Round در زبان Python
# برسی PDB یا Python Debugger
# custom iterator


# x = 123
# for i in x :
#     print(i)

# y = [1,2,3]
# x = iter(y)

# for i in y :
#     print(i)

# courses = ["python","sqlserver","ai"]

# for course in courses :
#     print(f"item : {course}")
    
# iterator = iter(courses)
# item = next(iterator)
# print(item)

# while True :
#     try :
#         item = next(iterator)
#         item = item + "ali"
#         print(f"item : {item}")
#     except StopIteration:
#         break

# generator
# yield


# ketab = ["page 1","page 2","page 3"]

# bookmark = iter(ketab)
# print(next(bookmark))
# print(next(bookmark))
# print(next(bookmark))


# list1 = []
# for i in range(1,100000001) :
#     list1.append(i)
    
# print(list1)

# def shomarande():
#     print("start")
#     return 1

# print(shomarande())

# def shomarande():
#     print("start")
#     yield 1
#     print("again")
#     yield 2
#     print("end")
#     yield 3

# text = shomarande()

# print(next(text))
# print(next(text))
# print(next(text))


# def aadi() :
#     return 1
#     return 2

# def herfeii():
#     yield 1
#     yield 2
    
# g = herfeii()
# print(next(g))
# print(next(g))


# def shomarandeh_ba_list(n) :
#     adad_ha = []
#     for i in range(1,n + 1) :
#         adad_ha.append(i)
#     return adad_ha

# natijeh = shomarandeh_ba_list(100_000_000)

# def shomarandeh_ba_generator(n) :
#     for i in range(1,n + 1) :
#         yield i

# natijeh = shomarandeh_ba_generator(100_000_000)
# item = next(natijeh)
# adad_ha = []

# for i in range(1,100_000_000) :
#     item = next(natijeh)
#     adad_ha.append(item)
    
# print(adad_ha)


# list_comp = [x * x for x in range(100_000_000)]
# print(list_comp)

# gen_exp = (x * x for x in range(100_000_000))
# print(gen_exp)
# print(list(gen_exp))

# import time
# import tracemalloc

# N = 10_000_000

# def benchmark(title , func) :
#     tracemalloc.start()
#     start = time.perf_counter()
    
#     res = func()
    
#     end = time.perf_counter()
#     current , peak = tracemalloc.get_traced_memory()
    
#     print(f" --- {title} ---")
#     print(f"zaman ejra : {end - start:0.4f}")
#     print(f"oje masraf ram : {peak / (1024 * 1024):.2f}")
    
#     return res

# benchmark(
#     "list comperhesion",
#     lambda : [i * 2 for i in range(N)]
# )

# benchmark(
#     "list comperhesion generator",
#     lambda : (i * 2 for i in range(N))
# )

# def tabeike_khat_aval_o_akhar_mindazeh(func):
    
#     def wrapper() :
#         print("-------------------------")
#         func()
#         print("-------------------------")
        
#     return wrapper

# @tabeike_khat_aval_o_akhar_mindazeh
# def salam():
#     print("saaaaalaaam bacheha ...")
    

# # salam = tabeike_khat_aval_o_akhar_mindazeh(salam)

# salam()
# print("-------------------------")
# salam()
# print("-------------------------")


# user = "ali"

# def login(func) :
    
#     def wrapper():
#         if user == "ali" :
#             print("ejazeh vorod dari ...")
#             func()
#         else :
#             print("ejazeh vorod nadari ....")
#     return wrapper

# @login
# def say_hello() :
#     print("salammmmm ....")

# say_hello()


user = "ali"

def login(func) :
    
    def wrapper(*args):
        if user == "ali" :
            print(args)
            print("ejazeh vorod dari ...")
            func(*args)
        else :
            print("ejazeh vorod nadari ....")
    return wrapper

@login
def say_hello(age) :
    print(f"salammmmm ....{age}")

say_hello(20)