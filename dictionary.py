#x={'name':'venugopal','age':19,'mobile':1234,'name':'venu'}
#x['class']='IX'
#print(x)
'''
s='velpulavenugopal'
output={}
for ch in s:
    output[ch]=s.count(ch)
print(output )
'''
s=''' venugopal is a good learner and venugopal is
good suppoter and he is quick lering every thing'''
'''
words=s.split()
output={}
for word in words:
    output[word]=words.count(word)
print(output)

romman={
    10:'X',
    9:'IX',
    5:'V',
    4:'IV',
    1:'I',
    }
n=int(input('enter a number'))
for i in romman.keys():
    q=n//i
    if q>0:
        print(romman[i]*q,end='')
        n=n%i

'''
x={'a':1,'b':2,'c':1}
#output={1:[a,c],2:[b]}
output={}
for i in x.keys():
    if x[i] not in output:
        output[x[i]]=[i]
    else:
        output[x[i]].append(i)
print(output)
        
