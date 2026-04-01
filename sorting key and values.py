'''
#sorting of key  and values :

x={'z':10,'y':90,'a':30,'b':20}
y=list(x.items())
for i in range(0,len(y)):
    for j in range(i+1,len(y)):
        if y[i][1]>y[j][1]:
            y[i],y[j]=y[j],y[i]
print(dict(y))

#dictionary comprehention

x={i:i**2 if i%2==0 else i**3 for i in range(1,11)}
print(x)
'''
x={ i:i*2 if i%2==0 else i for i in range(1,11)}
print(x)
