print("hello world")

age=15
if age>=18:
  print("age is 18 or more")
else:
  print("age is less than 18")

num=int(input("enter a number:"))
if num>0:
  print("positive")
elif num<0:
  print("negative")
else:
  print("zero")

price=12
quantity=5
total=price*quantity
print("price of 5 pens=",total,"rupees")

minutes=130
hours=minutes//60
remaining=minutes%60
print("full hours=",hours)
print("remaining minutes=",remaining)


marks=60
attendance=80
if marks>=35 and attendance>=75:
  print("pass")
else:
  print("fail")
