#Assignment 1
#1
num1=int(input("enter the num1 value"))
num2=int(input("enter the value of num2"))
op=num1 and num2
op1=num1 & num2
print(op, op1)
#2
print(num1 or num2)
print(num1|num2)
#3
print(not num1)
#4
print(20>num1>50)
#5
print(0 and num2)
#6
print(0 or num2)
#7
lis=['abc','def','ghi','jkl']
print('abc' in lis)
#8
print('mno'not in lis)
#9
print(num1 is num2)
#10
num1+=10
print(num1)
num2-=3
print(num2)
num1*=7
print(num1)
num2/=4
print(num2)
num1**=2
print(num1)
num1%=9
print(num1)

#Assignment2
#1
f_name=input("enter the 1st name")
l_name=input("enter the second name")
print(f_name+l_name)
#2
print(f_name*3)
#3
print(f_name[0])
#4
print(f_name[-1])
#5
print(len(f_name))
#6
strin="Lakshminarayana"
print(strin[0:5])
#7
print(strin[1:8])
#8
print(strin.upper())
#9
print(strin.lower())
#10
print(strin[::-1])

#Assignment 3
#1
str_name=input("enter the string")
print(str_name.count('a'))
#2
print(str_name.capitalize())
#3
print(str_name.title())
#4
num = input("enter numeric string")
print(num.zfill(5))
#5
ch = input("enter starting character")
print(str_name.startswith(ch))

#6
ch = input("enter ending character")
print(str_name.endswith(ch))

#7
old = input("enter old word")
new = input("enter new word")
print(str_name.replace(old, new))

#8
text = "   asdf   "
print(text.strip())

#9
spl = input("enter a string")
print(spl.split())

#10
words = ["abcd", "efg"]
print(" ".join(words))
