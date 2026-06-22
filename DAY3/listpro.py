import sys
list = [None]*10
print(list.__sizeof__())
print(sys.getsizeof(list))
for i in range(10):
    list[i]=i+1
    print(list.__sizeof__())
print(list)