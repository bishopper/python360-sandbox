# for i in range(1,4) :
#     print("ali")
    
# if 1 == 1 :
#     print("ali")

# x = [1,2,3,4,5,6,7,8,9,10,100]
# print(x)

# range(1,101)

# for age in [1,2,3] :
#     print(age)

# for age in (1,2,3) :
#     print(age)
    
# for age in {1,2,3} :
#     print(age)

x = {
    "name":"ali",
    "age" : 20
    }

# for i in x.keys():
#     print(i)

# for i in x.values():
#     print(i)


# for i,j in x.items():
#     print(i," : ",j)

# for i in [1,2,3] :
#     print(i+1)

age_ali = 20

# while age_ali < 30 :
#     print(f"ali kochiloei ... {age_ali}")
#     # age_ali += 1
#     age_ali = age_ali + 5

# while age_ali < 30 :
#     age_ali = age_ali + 1 
#     print(f"ali kochiloei ... {age_ali}")


# while age_ali < 30 :
#     if age_ali == 26 :
#         break
#     print(f"ali kochiloei ... {age_ali}")
#     age_ali = age_ali + 1
    
# ali_age = 20

# while ali_age < 30 :
#     print(f"ali age ...... {ali_age}")
    
#     ali_age+=1
    
#     if ali_age == 26 :
#         continue
    
# for i in range(1,4):
#     for j in range(4,8):
#         print(i , j)

# print("ali",end="*")

# ali_age = 20
# while ali_age < 30 :
#     pass

# x = ["sib","moz","porteghal"]
# for index,name in enumerate(x):
#     print(index , " : ",name)

# names = ["ali","reza","mohammad"]
# scores = [18,15,20,19]

# for name,score in zip(names,scores) :
#     print(name , " : ",score)

# def sey_hello() :
#     print("helllooooo ....")

# sey_hello()

# def ali(control) :
#     # work
#     print(f"work with {control}")
    
#     # ye chizi bargardoneh
#     return "ostad anjam shoooood ...."

# res = ali(control="panasonic")
# print(res)

# def ali() :
#     # work
#     print(f"work ....")
    
#     # ye chizi bargardoneh
#     return "ostad anjam shoooood ...."

# res = ali()
# print(res)


# def moarefi(name ,family,age) :
#     print(name,age)
    
# moarefi("ali","rezaei",age = 20)



# def jam(aadaad1,*aadaad2,**aadaad3):
#     # print(adadad)
#     # print(type(adadad))
    
#     total = 0
    
#     # for adad in adadad.values() :
#     #     total += adad
    
#     return aadaad1,aadaad2,aadaad3

# res1,res2,res3 = jam(1,2,3,4,adad1 = 2,adad2 = 3)
# print(res1)
# print(res2)
# print(res3)


x = 10

def main():
    global x
    x = 1
    print(x)

main()
print(x)