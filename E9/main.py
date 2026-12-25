# file1 = open('note.txt' , 'r')

# txt = file1.readline()
# print(txt)

# r = 10 / 0

# file1.close()


# with open('note.txt','r' , encoding='utf-8') as file1 : 
#     txt = file1.readline()
#     print(txt)


# with open('note.txt','r' , encoding='utf-8') as file1 : 
#     txt = file1.readlines()
#     for i in txt :
#         # print(f"{i!r}")
#         # print(repr(i))
#         # print(rf"{i}")

# with open('note.txt','r' , encoding='utf-8') as file1 : 
#     for i in file1.readlines() :
#         print(i)

# name = "ali"
# print(rf"my \name is {name}")

# txt = 1
# print(txt)

# with open('note2.txt','w' , encoding='utf-8') as file2 : 
#     file2.write("python 360 degree")

list1 = [1,2,3,4,5]

# with open('note2.txt','w' , encoding='utf-8') as file2 : 
#     for i in list1 :
#         file2.write(f"{i}\n")
  
# with open('note2.txt','w+' , encoding='utf-8') as file2 : 
#     for i in list1 :
#         file2.write(f"{i}")
        
#     file2.seek(0)
        
#     txt = file2.readlines()
#     print(txt)
      
      
# import os

# home = os.path.expanduser("~")
# # print(home)
# full_path = os.path.join(home,"folder1","folder2","file.txt")
# parent1 = os.path.dirname(full_path)
# print(parent1)


# from pathlib import Path

# print(Path.home())
# full_path = Path.home() / "folder1" / "folder2" / "file.txt"
# print(full_path.parent)
# print(full_path.parent.parent)
# print(full_path.parent.parent.parent)

# print(full_path.stem)

# import os 

# home = os.getcwd()

# my_path = os.path.join(home,"folder1","folder2","note3.txt")


# from pathlib import Path

# my_path = Path(__file__).resolve().parent / "folder1" / "folder2" / "note3.txt"
# print(my_path)

# with open(my_path ,"r") as f :
#     t = f.readline()
#     print(t)

# import csv

# users = [
#     {"name" : "hasan","family":"hoseini","age":31},
#     {"name" : "shayan","family":"yaghmaei","age":25}
# ]

# with open("note4.csv",'a',encoding='utf-8',newline="") as f :
#     writer = csv.DictWriter(f,fieldnames=["name","family","age"])
#     writer.writeheader()
#     writer.writerows(users)

# with open("note4.csv",'r',encoding='utf-8',newline="") as f :
#     f_values = csv.DictReader(f)
    
#     for r in f_values :
#         print(f"{r["name"]} --- {r["family"]} --- {r["age"]}")
    
    
import json

user1 = {"name" : "حسن","family":"حسنی","age":31}

json_text = json.dumps(user1,ensure_ascii=False,indent=10)
print(json_text)

data = json.loads(json_text)
print(data)

