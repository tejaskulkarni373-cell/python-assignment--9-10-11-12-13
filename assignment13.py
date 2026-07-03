#q1

length = int(input("Enter length: "))
width = int(input("Enter width: "))

area = length * width

print("Area =", area)



#q2

radius = int(input("Enter radius: "))

area = 3.14 * radius * radius

print("Area =", area)




#q3

num = int(input("Enter a number: "))

sum = 0

for i in range(1, num):
    if num % i == 0:
        sum = sum + i

if sum == num:
    print("Perfect Number")
else:
    print("Not Perfect Number")




#q4

num = int(input("Enter a number: "))

print(bin(num))




#q5

marks = int(input("Enter marks: "))

if marks >= 75:
    print("Distinction")
elif marks >= 60:
    print("First Class")
elif marks >= 50:
    print("Second Class")
else:
    print("Fail")