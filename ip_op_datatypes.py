#1'''
name=input("enter your name")
print(name)
#2
reg=input("enter your name")
age=int(input("enter the age"))
print("reg no:",reg,"age:",age)
#3
print(type(reg))
print(type(age))
#4
num1=int(input("enter num1 value"))
num2=int(input("enter num2 value"))
print("sum of num1 and num2 is",num1+num2)
#5
num3=float(input("enter num1 value"))
num4=float(input("enter num2 value"))
print("sum of num1 and num2 is",num3+num4)
#6
com=2j+3
print("real part",com.real)
print("imag part",com.imag)
#7
a=True
b=False
print(a,b)
print(type(a))
print(type(b))
#8
sing='string'
print(sing)
#9
doub="STRING"
print(doub)
#10
trip="""String"""
print(trip)

#Assignment 2
#1
lis=[10,20,30,40,50]
print(lis)
#2
print(lis[0])
print(lis[-1])
#3
lis[0]=70
print(lis)
#4
tup=(1,2,3,4,5)
print(tup)
#5
print(tup[0])
print(tup[-1])
#6
'''tup[0]=9
print(tup) TypeError: 'tuple' object does not support item assignment'''
#7
sett={1,3,4,3,5}
print(sett)
#8
dic={"name":"Nayana","age":22,"regno":103}
print(dic)
#9
print(dic["age"])
#10
dic['regno']=242
print(dic)

#Assignement 3
# Converting int to float,complex,boolean,string,list,tuple,set,dict :

num1=10
print(num1, type(num1))  #10 <class 'int'>

f=float(num1)
print(f, type(f))        #10.0 <class 'float'>

c=complex(num1)
print(c, type(c))

st=str(num1)
print(st, type(st))

# Converting int to list
l=list(num1)  #TypeError
print(l, type(l))

# Converting int to tuple
t=tuple(num1) #TypeError
print(t, type(t))

# Converting int to set
s=set(num1)
print(s, type(s))

# Converting int to dict
d=dict(num1)
print(d, type(d))

# Converting float to int,complex,boolean,string,list,tuple,set,dict :

num1=10.0
print(num1, type(num1))

f=float(num1)
print(f, type(f))

c=complex(num1)
print(c, type(c))

st=str(num1)
print(st, type(st))


l=list(num1)
print(l, type(l))


t=tuple(num1)
print(t, type(t))


s=set(num1)
print(s, type(s))


d=dict(num1)
print(d, type(d))

# Converting complex to float,int,boolean,string,list,tuple,set,dict :

num1=10j+8
print(num1, type(num1))

f=float(num1)
print(f, type(f))

c=complex(num1)
print(c, type(c))

st=str(num1)
print(st, type(st))

l=list(num1)
print(l, type(l))


t=tuple(num1)
print(t, type(t))

s=set(num1)
print(s, type(s))


d=dict(num1)
print(d, type(d))
# Converting boolean to float,complex,int,string,list,tuple,set,dict :

num1=True
print(num1, type(num1))

f=float(num1)
print(f, type(f))

c=complex(num1)
print(c, type(c))

st=str(num1)
print(st, type(st))

l=list(num1)
print(l, type(l))

t=tuple(num1)
print(t, type(t))

s=set(num1)
print(s, type(s))

d=dict(num1)
print(d, type(d))
# Converting list to float,complex,boolean,string,int,tuple,set,dict :

num1=[1,2,3,4]
print(num1, type(num1))

f=float(num1)
print(f, type(f))

c=complex(num1)
print(c, type(c))

st=str(num1)
print(st, type(st))


l=list(num1)
print(l, type(l))


t=tuple(num1)
print(t, type(t))

s=set(num1)
print(s, type(s))

d=dict(num1)
print(d, type(d))
# Converting tuple to float,complex,boolean,string,list,int,set,dict :

num1=(1,8,9,6)
print(num1, type(num1))

f=float(num1)
print(f, type(f))

c=complex(num1)
print(c, type(c))

st=str(num1)
print(st, type(st))

l=list(num1)
print(l, type(l))


t=tuple(num1)
print(t, type(t))


s=set(num1)
print(s, type(s))

d=dict(num1)
print(d, type(d))
# Converting set to float,complex,boolean,string,list,tuple,int,dict :

num1={1,3,4,2,3,8}
print(num1, type(num1))

f=float(num1)
print(f, type(f))

c=complex(num1)
print(c, type(c))

st=str(num1)
print(st, type(st))

l=list(num1)
print(l, type(l))

t=tuple(num1)
print(t, type(t))

s=set(num1)
print(s, type(s))

d=dict(num1)
print(d, type(d))
# Converting dict to float,complex,boolean,string,list,tuple,set,int :

num1={"name":"Nayana","age":22}
print(num1, type(num1))

f=float(num1)
print(f, type(f))

c=complex(num1)
print(c, type(c))

st=str(num1)
print(st, type(st))

l=list(num1)
print(l, type(l))

t=tuple(num1)
print(t, type(t))

s=set(num1)
print(s, type(s))

d=dict(num1)
print(d, type(d))
# Converting string to float,complex,boolean,int,list,tuple,set,dict :

num1="String"
print(num1, type(num1))

f=float(num1)
print(f, type(f))

c=complex(num1)
print(c, type(c))

st=str(num1)
print(st, type(st))

l=list(num1)
print(l, type(l))

t=tuple(num1)
print(t, type(t))

s=set(num1)
print(s, type(s))

d=dict(num1)
print(d, type(d))

'''
int → float, complex, bool, str : Possible
int → list, tuple, set, dict : Not possible (TypeError)
float → int, complex, bool, str : Possible
float → list, tuple, set, dict : Not possible (TypeError)
complex → bool, str : Possible
complex → int, float, list, tuple, set, dict : Not possible (TypeError)
bool → int, float, complex, str : Possible
bool → list, tuple, set, dict : Not possible (TypeError)
str → int, float, complex, bool, list, tuple, set : Possible
str → dict : Not possible (TypeError)
list → tuple, set, bool, str : Possible
list → int, float, complex, dict : Not possible (TypeError)
tuple → list, set, bool, str : Possible
tuple → int, float, complex, dict : Not possible (TypeError)
set → list, tuple, bool, str : Possible
set → int, float, complex, dict : Not possible (TypeError)
dict → list, tuple, set, bool, str : Possible
dict → int, float, complex : Not possible (TypeError)
'''
#Assignment 4
nums1=int(input("enter the num1"))
nums2=int(input("enter the num2"))

#1
print(nums1>nums2)
#2
print(nums1==nums2)
#3
print(nums1>0)
#5
print(nums1-nums2<50)
#4
print(nums1-nums2>100)
#6
print(nums1*nums2==0)
#7
print(nums1%nums2==0)
#8
print(nums1>=10 and nums1<=50)
#9 and 10
print(nums1>nums2)
print(nums1<nums2)
print(nums1>=nums2)
print(nums1<=nums2)
print(nums1==nums2)
print(nums1!=nums2)
