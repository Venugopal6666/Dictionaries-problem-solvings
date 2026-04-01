'''
#x={'name':'ravi','age':21,'marks':85}

#grade id adding
x['grade']='A'
print(x)

#updating marks
x['marks']=90
print(x)

#deleting age

del x['age']
print(x)

#printing keys
for i in x.keys():
    print(i)

#printing values
for i in x.values():
    print(i)

#printing key-value pairs

for i in x.items():
    print((i)

#sum of values
x={'a':10,'b':20,'c':30}
res=sum(x.values())
print(res)

#minimum key value
x={'a':10,'b':20,'c':30}
res=min(x.keys())
print(res)

#maximum key value
x={'a':10,'b':20,'c':30}
res=max(x.keys())
print(res)

#word frequency count
s="hello hello python world world world"
words=s.split()
output={}
for word in words:
    output[word]=words.count(word)
print(output)

#merge 2 dictionaries
x={'a':10,'b':20,'c':30}
y={'d':40,'e':50}
x.update(y)
print(x)

#sorting values in dictionaries
x={'a':20,'b':100,'c':10,'d':200,'e':5}
y=list(x.items())
for i in range(0,len(y)):
    for j in range(i+1,len(y)):
        if y[i][1]>y[j][1]:
            y[i],y[j]=y[j],y[i]
print(dict(y))

#studen top marks name
students = {
    's1': {'name':'Ravi','marks':85},
    's2': {'name':'Arun','marks':92},
    's3': {'name':'Priya','marks':78}
}

res=students['s2']['name']
print(res)

#highest marks studnt name
students = {
    's1': {'name':'Ravi','marks':85},
    's2': {'name':'Arun','marks':92},
    's3': {'name':'Priya','marks':78}
}
res=students['s2']['name']
print(res)

#average student marks
students = {
    's1': {'name':'Ravi','marks':85},
    's2': {'name':'Arun','marks':92},
    's3': {'name':'Priya','marks':78}
}
res=students['s3']['marks']
print(res)

#cheapest fruit
x={'apple':50,'banana':20,'cherry':75,'dates':30}
y=list(x.items())
output=(y[1])
print(output)

#expensive fruit
x={'apple':50,'banana':20,'cherry':75,'dates':30}
y=list(x.items())
print(y[2])


#character count program
x='banana'
output={}
for i in x:
    output[i]=x.count(i)
print(output)

#commom keys in 2 dictionaries
x={'a':1,'b':2,'c':3}
y={'d':5,'a':1,'e':6}
res=x.keys()
output=y.keys()
result=set(res&output)
print(result)
'''
students = {
    's1': {'name':'Ravi','marks':85},
    's2': {'name':'Arun','marks':92},
    's3': {'name':'Priya','marks':78}
}
value=students
avg=sum(values)/len(value)
print('average marks is',avg)





