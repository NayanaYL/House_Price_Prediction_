#list operations
lst = [10, 20, 30, 40]
print(lst)
#Indexing
print(lst[0])
print(lst[-1])
#Slicing
print(lst[1:3])
#append()
lst.append(50)
print(lst)
#insert()
lst.insert(1, 15)
print(lst)
#extend()
lst.extend([60, 70])
print(lst)
#remove()
lst.remove(15)
print(lst)
#pop()
lst.pop()
print(lst)
#del
del lst[0]
print(lst)
#clear()
lst.clear()
print(lst)
#Updating elements
lst = [1, 2, 3]
lst[1] = 20
print(lst)
#count()
lst = [1, 2, 2, 3]
print(lst.count(2))
#index()
print(lst.index(3))
#sort()
lst.sort()
print(lst)
#reverse()
lst.reverse()
print(lst)
#copy()
new_lst = lst.copy()
print(new_lst)

#tuple operations
t = (10, 20, 30, 40)
print(t)
#Accessing Elements
print(t[0])
print(t[-1])
#Slicing
print(t[1:3])
#count()
t = (1, 2, 2, 3)
print(t.count(2))
#index()
print(t.index(3))
#Packing
t = 1, 2, 3
print(t)
#Unpacking
a, b, c = t
print(a, b, c)
