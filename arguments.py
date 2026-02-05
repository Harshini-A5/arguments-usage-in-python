#positional arguments and keyword arguments
'''def details(id,name,age):
    id=10
    name="harshini"
    age=20
    print(id,name,age)
details()'''

'''def details(id,name,age):
    id=10
    name="harshini"
    age=20
    print(id,name,age)
details(id,name,age)'''

'''def details(id,name,age):
    id=10
    name="harshini"
    age=20
    print(id,name,age)
details(id="id",name="name",age="age")'''

'''def details(id,name,age):
    id=10
    name="harshini"
    age=20
    print(id,name,age)
details(id=id,name=name,age=age)'''

'''def details(id,name,age):
    id=10
    name="harshini"
    age=20
    print(id,name,age)
details(20,"hasini",17)'''

'''def details(id,name,age):
    print(id,name,age)
details(20,"hasini",17)'''

'''def details(id,name,age):
    print(id,name,age)
details(id=30,name="satya",age=45)'''

'''def details(id,name,age):
    print(id,name,age)
details(23,23,"padma")'''

'''def details(id,name,age):
    print(id,name,age)
details(age=30,name="satya",id=45)'''

'''def details(id,name,age):
    print(id,name,age)
details(id="id",name="name",age="age")
details(age=30,name="satya",id=45)'''



'''def grocery(item,price):
    print("item is %s" %item)
    print("price is %.2f" %price)
grocery("sugar",100)'''

'''def grocery(item="rice",price=1200):
    print("item is %s" %item)
    print("price is %.2f" %price)
grocery()'''

'''def grocery(item,price=200):
    print("item is %s" %item)
    print("price is %.2f" %price)
grocery("dhal")'''

'''def grocery(item="ghee",price):#a nondefault argument(price) should foloow default arguments(item)
    print("item is %s" %item)
    print("price is %.2f" %price)
grocery(500)'''


'''def grocery(price,item="ghee"):#a nondefault argument(price) should foloow default arguments(item)
    print("item is %s" %item)
    print("price is %.2f" %price)
grocery(500)'''




#task
#cakename,price,quantity
'''def task(cake,price,quantity):
    print("cake name is : %s" %cake)
    print("price is: %d"%price)
    print("quantity is: %s" %quantity)
task("redvelvet cake",800,"2kg" )'''

'''def task(cake="red velvet",price=900,quantity="3kg"):
    print("cake name is : %s" %cake)
    print("price is: %d"%price)
    print("quantity is: %s" %quantity)
task()'''



#star argument->used to unpack elements  or used to store multiple values ina variable
'''a=[2,3,4,5,6,7,8,9]
print(a)
print(*a)'''


'''a=(2,3,4,5,6,7,8,9)
print(a)
print(*a)'''

'''a={2,3,4,5,6,7,8,9}
print(a)
print(*a)'''

'''c={"year":2026,"month":2}
print(c)
print(*c)'''

'''a,b,c=2,3,4,5,6,7,8,9
print(a,b,c)'''#error

'''a,b,c=2,3,4
print(a,b,c)'''

'''*a,b,c=2,3,4,5,6,7,8,9
print(a,b,c)'''

'''a,*b,c=2,3,4,5,6,7,8,9
print(a)
print(*b)
print(c)'''

'''*a,*b,c=2,3,4,5,6,7,8,9
print(*a)
print(*b)
print(c)'''#multiple star expressions are not allowed

'''a,b,c="codegnan"
print(a)
print(b)
print(c)'''#error

'''a,b,c="cod"
print(a)
print(b)
print(c)'''


'''*a,b,c="codegnan"
print(*a)
print(*b)
print(c)'''
