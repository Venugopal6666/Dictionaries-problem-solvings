dtormapping={
    10:'X',
    9:'IX',
    5:'V',
    4:'IV',
    1:'I',
    }
num=int(input('enter a number'))
for i in dtormapping.keys():
    q=num//i
    if q>0:
        print(dtormapping[i]*q,end='')
        num=num%i
