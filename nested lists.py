#nested datastructure
'''
x=[(1,2),(7,4),(5,6)]
x.sort()
print(x)

x=[(1,8),(2,9),(3,7),(4,1)]
for i in range(0,len(x)):
    for j in range(i+1,len(x)):
        if x[i][1]>x[j][1]:
            x[i],x[j]=x[j],x[i]
print(x)
'''
x={'z':10,'y':20,'c':3,'a':100}
#output:sorted keys={a:100,c:3,y:20,z:30}
#output:sorted values={c:3,y:20,z:30,a:100}
res=list(x.items())
for i in range(0,len(res)):
    for j in range(i+1,len(res)):
        if res[i][0]>res[j][0]:
            res[i],res[j]=res[j],res[i]
print(dict(res))                                          
         
