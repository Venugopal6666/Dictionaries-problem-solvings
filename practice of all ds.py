'''
#list

list1=[1,2,2,3,4,4,5]
new_list=[]
for i in list1:
    if i not in new_list:
        new_list.append(i)
print(new_list)

#tuple
t1=(1,2,2,3,4,4,4,5)
count=0
dic={}
for i in t1:
    if i in dic:
        count=count+1
    else:
        dic[i]=1
print(dic)

#set
s1={1,2,3}
s2={2,3,4}
s3={3,4,5}
print('union',s1|s2|s3)
print('intersection',s1&s2&s3)

#dictionary
d={'a':10,'b':25,'c':18}
max_num=float('-inf')
max_key=None
for i in d:
    if d[i]>max_num:
        max_num=d[i]
        max_key=i
print(max_key)

#list
list1=[10,25,7,30,15]
first=float('-inf')
second=float('-inf')
for i in list1:
    if i>first:
        second=first
        first=i
    if i>second and i<first:
        second=i
print('second largest',second)
'''
#tuple
t1=(1,2,2,3,4)
new_list=[]
unique=True
for i in t1:
    if i in new_list:
        unique=False
        break
    else:
        new_list.append(i)
if unique:
    print('All unique')
else:
    print('not unique')



























