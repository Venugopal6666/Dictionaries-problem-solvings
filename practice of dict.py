#2). Write a Python function to remove duplicate characters from a given string while preserving the order of first occurrences.
#        Input:programming
#       Output:progamin
s='programming'
def isremove(s):
    output=[]
    for i in range(len(s)):
        if i not in output:
            output.append(i)
    return output
res=isremove(s)
print(res)
    



'''
x={1:'a',2:'z',3:'c',4:'y'}
y=list(x.items())
for i in range(0,len(y)):
    for j in range(i+1,len(y)):
        if y[i][1]>y[j][1]:
            y[i],y[j]=y[j],y[i]
print(dict(y))

x=[1,2,3,4,5,1,2,3,5,6,7]
output={}
for i in x:
    if i in output:
        output[i]+=1
    else:
        output[i]=1
print(output)
'''
