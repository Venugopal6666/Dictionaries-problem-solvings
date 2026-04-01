#Write a Python program to sort only the integers in a mixed list, keeping the 
#positions of the non-integer elements unchanged. 
#Input: [30, "py", 50, 80, 30, "jy", 20] 
#Output: [20, "py", 30, 30,  50,”jy”, 80]
'''
l=[30, "py", 50, 80, 30, "jy", 20]
l1=[]
for i in l:
    if type(i)==int:
        l1.append(i)
        l1.sort()
o=[]
idx=0
for i in l:
    if type(i)==int:
        o.append(l1[idx])
        idx=idx+1
    else:
        o.append(i)
print(o)
'''
#)  Write a Python program using list comprehension to find the common elements from two lists. 
#Input: a = [1, 2, 3, 4], b = [3, 4, 5, 6] 
#Output : [3, 4]
'''
a=[1,2,3,4]
b=[3,4,5,6]
#method 1
n=[i for i in a if i in b]
print(n)
#method 2
s1=set(a)
s2=set(b)
print(list(s1&s2))
#method 3
l=[]
for i in a:
    if i in a and i in b:
        l.append(i)
print(l)
'''
#)  Write a Python program to get the squares of even numbers only from a list using list comprehension. 
#Input : [1, 2, 3, 4, 5, 6] 
#Output: [4, 16, 36]
'''
l=[1,2,3,4,5,6]
n=[ i**2 for i in l if i%2==0]
print(n)
'''
#)  write a python program count how many properly pairs 
#input a = “()()()))((())” 
#output :  5
'''
s='()()()))((())'
open=0
pair=0
for i in s:
    if i ==')':
        open+=1
    elif i=='(' and open>0:
        pair+=1
        open-=1
print(pair)
'''

        
















