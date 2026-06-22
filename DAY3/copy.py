import copy

list1 = []
for i in range(10):
    list1.append(i+1)
list2=copy.copy(list1)
print(list2)
