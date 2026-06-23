#string
name="python"
print("name is ",name)
print(name[2])
print(name[-3])
print(name[0:5])
print(name[:6])
print(name[2:6])
print(name[::2])
print(name[::3])
print(name[::-2])
print(len(name))
print(name.upper())
print(name.lower())
print(name.title())
print(name.capitalize())
print(name.count('y'))
print(name.index('y'))
print(name.strip())
print(name.rstrip())
print(name.lstrip())
print(name.replace('python','java'))
print(name.isalpha())
print(name.isdigit())
print(name.islower())
print(name.startswith('s'))
print(name.endswith(''))


#list
fruit=["apple","banana","orange","grapes"]
print(fruit,type(fruit))
print(fruit[3])
print(fruit[1:3])
list1=[["apple","banana"],["orange","grapes"]]
print(list1[1][0])

list2=["apple","banana","lichi"]
list2.append("orange")
print(list2)
list2.pop("apple")
print(list2)
list2.insert(2,"kiwi")
print(list2)




text="""my name is aditya 
i am working as an inter in sumago infotech nashik
i amm a software developer
iam a student of full stack development"""
print(text)