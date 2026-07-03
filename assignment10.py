#q1

a=int(input("enter a number:"))
for i in range(1,11):
    print(a*i)


#q2

num=int(input("enter a number:"))

sum=0

for i in range(1,num+1):
    sum=sum+i

print(sum)


#q3
a=int(input("enter a number:"))

fact=1
for i in range(1,a+1):
    fact=fact*i 

print("factorial=",fact)


#q4
a=int(input("enter a number: "))
for i in range(2,a+1,2):
    print(i,end=" ")



#q5
a=int(input("enter a number:"))
for i in range(1,a+1,2):
    print(i,end=" ")