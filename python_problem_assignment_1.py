#Section 1: Variable Assignment
#1
tamal_age, forhad_age = 27, 29
print(f"Age of Tamal is {tamal_age} & Age of Forhad is {forhad_age}")
#2
pi = 3.1416
radius = 5
area_of_circle = pi * radius ** 2
print(f"The area of a circle with radius {radius} is {area_of_circle:.3f}")

#Section 2: Data Types
#1
x = "Hello"
y = 25
z = 3.14
tamal = True
print(f"data type of {x} is : {type(x)}")
print(f"data type of {y} is : {type(y)}")
print(f"data type of {z} is : {type(z)}")
print(f"data type of {tamal} is : {type(tamal)}")


#2
x = eval(input("Enter a value: "))
print(f"print the type of x is : {type(x)}")

#3
x = "100"
y = int(x)
z = y*5
print(f"The result is : {z}")

#Section 3: Operators
#1
a,b =10,5
print(f"Addition : {a}+{b}={a+b}")
print(f"Subtraction : {a}-{b}={a-b}")
print(f"Multiplication : {a}*{b}={a*b}")
print(f"Division : {a}/{b}={a/b}")
print(f"Modulus : {a}%{b}={a%b}")

#2
x = int(input("write the num1:"))
y = int(input("write the num2:"))
print("Greater than",x>y) 
print("Less than:",x<y)
print("Equal:",x==y)

#3
x = int(input("write a int number:"))
y = 10 < x < 50
print("Is between 10 and 50:",y)

#4
x = int(input("write your number:"))
check = x % 3 == 0 and x % 5 == 0
print("Divisible by 3 And 5 : ", check)

#Section 4: Type Casting
#1
x = float(input("write a number:"))
y = int(x)
print(f"float is:{x} and integer is {y}")
#2
x =input("write the string: ")
y = int(x)
result = y + 10
print(f"The result is : {result}")

#Section 5: Conditions(If-Else)
#1
x = int (input("write the number:"))
if x>0:
  print(f"{x} is positive number")
elif x<0:
  print(f"{x} is negative number")
else:
  print("It's zero")
#2
x = int(input("Give your 1st number: "))
y = int(input("Give your 2nd number: "))
if x>y:
     print(f"{x} is the largest one")
else:
     print(f"{y} is the largest one")
#3
x = int (input("Number: "))
if x % 2 == 0:
   print(f"{x} is an even number")
else:
   print(f"{x} is an odd number")

#4
marks = int(input("Students's mark: "))
if marks >= 90:
    print("Student grade is : A")
elif marks < 90 and marks > 74:
    print("Student grade is : B")
elif marks < 75 and marks > 49:
    print("Student grade is : C")
else:
    print("Student grade is : Fail")
#5
year = int(input("Enter the year: "))
if (year % 4 == 0 and year % 100 !=0) or (year % 400 == 0):
    print(f"{year} is leap year")
else:
    print(f"{year} is not  a leap year")
    