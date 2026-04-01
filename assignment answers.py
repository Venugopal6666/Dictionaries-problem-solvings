'''
x={'abc':1,'a':2,'ab':3}
y=list(x.items())
for i in range(0,len(y)):
    for j in range(i+1,len(y)):
        if y[i][0]>y[j][0]:
            y[i],y[j]=y[j],y[i]
print(dict(y))

x={'a':'hi','b':'hello','c':'hey'}
max_len=0
longest_key=''
for key,value in x.items():
    if len(value)>max_len:
        max_len=len(value)
        longest_key=key
print(longest_key)
print(max_len)
print(value)

s='banana'
result={}
for i,ch in enumerate(s):
    if ch not in result:
        result[ch]=[]
    result[ch].append(i)
print(result)
'''
gen=( i*i for i in range(10))
for i in gen:
    print(i)
