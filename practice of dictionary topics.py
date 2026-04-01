'''
x={}
x['name']='venu'
x['age']=21
x['salary']=50000
print(x)

x={'name':'venugopal','mobile':7873848366,'age':21,'gender':'male'}
print(x['name'])

x={'name':'venugopal','mobile':7873848366,'age':21,'gender':'male'}
res=x.setdefault('name')
print(res)

x={'name':'venugopal','mobile':7873848366,'age':21,'gender':'male'}
del x['name']
print(x)

#x={'name':'venugopal','mobile':7873848366,'age':21,'gender':'male'}
x={ i for i in range(1,11) if i%2!=0 }
print(x)

x={'a':1,'b':2,'c':3}
y={'d':4,'e':6,'f':6}
x.update(y)
print(x)

x={'a':10,'b':20,'c':30,'z':100}
print(max(x.keys()))
print(min(x.keys()))

x={'name':'venugopal','mobile':7873848366,'age':21,'gender':'male'}
y=list(x.items())
for i in range(0,len(y)):
    for j in range(i+1,len(y)):
        if y[i][0]>y[j][0]:
            y[i],y[j]=y[j],y[i]
print(dict(y))


x={'name':'venugopal','mobile':7873848366,'age':21,'gender':'male'}
key='book'
if key in x:
    print('key is existing')
else:
    print('key is not existing')
'''
'''
x={'a':10,'b':20,'c':30}
if x['a']>x['b'] and x['a']>x['c']:
    print(x['a'])
if x['b']>x['a'] and x['b']>x['c']:
    print(x['b'])
else:
    print(x['c'])
'''
x={'a':10,'b':20,'c':30}
y=list(x.items())
for i in range(0,len(y)):
    for j in range(i+1,len(y)):
        for z in range(j+1,len(y)):
            if y[i][0]>y[j][0] and y[i][0]>y[z][0]:
                print(y[i][0])
            if y[j][0]>y[i][0] and y[j][0]>y[z][0]:
                print(y[j][0])
            else:
                print(y[z][0])
'''
x={'a':10,'b':20,'c':30}
value=50
if value in x.values():
    print('value is existing')
else:
    print('value is not existing')

x={'a':10,'b':20,'c':30}
res=x.pop('a')
print(res)
print(x)

x={'a':1,'b':2,'c':3}
rev={v:k for k,v in x.items()}
print(rev)


x={'a':1,'b':2,'c':3}
y={'z':6,'y':4,'r':9}
x.update(y)
print(x)
'''




















