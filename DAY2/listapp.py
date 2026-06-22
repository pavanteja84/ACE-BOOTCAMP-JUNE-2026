list=[]
n=int(input("Enter no of Elements:"))
for i in range(n):
    element=int(input("Enter elements:"))
    list.append(element)
list.append("Apple")
list.insert(3,9)
list.extend(["Banana",6,0.5])
print(list)