#q1

def display():
    print("jay ganesh")
display()



#q2

def CHKGreater():

    if a>b:
        print(a,"is greater")

    else:
        print(b,"is greater")

a=int(input("enter first number: "))
b=int(input("enter second number: "))

CHKGreater()


#q3
def square(no):
    print(no*no)
a=int(input("enter a number:"))
square(a)



#q4
def cube(no):
    print(no*no*no)
a=int(input("enter a number: "))
cube(a)



#q5
def divisible(no):
    if no%3 ==0 and no%5==0:
        print("divisible by 3 and 5")

    else:
        print("not divisble by 3 and 5")

a=int(input("enter a number:"))

divisible(a)

