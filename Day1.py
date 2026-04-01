#Dictionaries:
'''
d={'name':'venugopal',
   'mobile':1927247,
   'address':'jhchbhc',
   'mobile':00000000,
   }
print(d)
'''
#Dictionary comprehenstion:
'''
d={i:i**2 if i%2==0 else i*3 for i in range(1,11)}
print(d)

d={'name':'venugopal',
   'mobile':1927247,
   'address':'jhchbhc',
   }
for i in d:
    print(i,d[i])
'''
'''
n=int(input('enter a number'))
for n in range(2,n):
    for i in range(2,n//2+1):
        if n%i==0:
            break
    else:
        print(n,end=' ')
'''
for n in range(2,101):
    for i in range(2,n//2+1):
        if n%i==0:
            break
    else:
        print(n,end=' ')
