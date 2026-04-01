'''
x={i:i**2 if i%2==0  else  i**3 for i in range(1,11) }
print(x)

output={}
for i in range(1,11):
    if i%2==0:
        output[i]=i**2
    else:
        output[i]=i**3
print(output)

x={'a':20,'c':30,'d':40,'b':10}
y=list(x.items())
for i in range(0,len(y)):
    for j in range(i+1,len(y)):
        if y[i][0]>y[j][0]:
            y[i],y[j]=y[j],y[i]
output={k:v for k,v in y }
print(output)

x={'a':20,'c':30,'d':40,'b':10}
y={'e':20,'name':'venu'}
x.update(y)
print(x)

students = {
    's1': {'name':'Ravi','marks':85},
    's2': {'name':'Arun','marks':92},
    's3': {'name':'Priya','marks':78}
}
res=students['s2']['marks']
print(res)

d1 = {'a': 100, 'b': 200}
d2 = {'x': 300, 'y': 200}
d1.update(d2)
print(d1)


students = {
    's1': {'name':'Ravi','marks':85},
    's2': {'name':'Arun','marks':92},
    's3': {'name':'Priya','marks':78}
}
res=students['s2']['name']
print(res)
'''

x = {'a': 10, 'b': 20, 'c': 30}
res=max(x)
output=min(x)
print(output)
print(res)

'''
x = {'a': 10, 'b': 20, 'c': 30}
key='d'
if key in x:
    print('exits')
else:
    print('not exits')
'''











