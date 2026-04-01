'''
student={'name':'venu','age':21,'mobile':1234}
print(student['name'])
print(student['age'])
student.update({'intial':'velpula','skill':'python'})
student['age']=30
print(student)

employee={'id':1234,'name':'venu','salary':50000}
employee['salary']=100000
print(employee)
del employee['salary']
print(employee)

n=[1,2,-3,20]
x=['positive'if n>0 else 'negitive'  for n in n  ]
print(x)

n=[1,-2,3,-4]
x=['positive'if i>0 else 'negative' for i in n]
print(x)

a=10
b=20
c=30
list1=[a,b,c]
print(list1)

x=[1,2,3]
a,b,c=x
print(a,b,c)

numbers=[10,20,30,40,50]
*a,b=numbers
print(a)
print(b)
'''
t1=(1,2,3,4,5)
a,*b,c=t1
print(a)
print(b)
print(c)

























