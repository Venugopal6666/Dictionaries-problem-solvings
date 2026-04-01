#dictionary comprehention
'''
output={}
for i in range(1,11):
    output[i]=i
print(output)
'''
#comprehention
'''
output={i:i for i in range(1,11) if i%2==0}
print(output)

output={i:i**2 if i%2==0 else i**3 for i in range(1,11)}
print(output)

output={}
for i in range(1,11):
    if i%2==0:
        output[i]=i**2
    else:
        output[i]=i**3
print(output)

x={'z':10,'y':20,'a':1,'b':100}
y=(list(x.items()))
for i in range(0,len(y)):
    for j in range(i+1,len(y)):
        if y[i][1]>y[j][1]:
            y[i],y[j]=y[j],y[i]
output={k:v for k,v in y}
print(output)
'''
print(dir(dict)) 
