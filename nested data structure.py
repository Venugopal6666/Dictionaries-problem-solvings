'''
x=([1,2],[3,4],5)
x[0].append(100)
print(x)

x={1,2,(3,4),5}
print(x)
'''
marks={
    'venu':{'eng':50,'hindi':50},
    'gopi':{'eng':90,'hindi':90},
    'mani':{'eng':100,'hindi':100},
    'chitti':{'eng':100,'hindi':90},
    }
res=sum(marks['venu'].values())
print(res)
