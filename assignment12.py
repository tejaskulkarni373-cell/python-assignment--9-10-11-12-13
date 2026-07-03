#q1

ch = input("Enter a character: ")

if ch == 'a' or ch == 'e' or ch == 'i' or ch == 'o' or ch == 'u':
    print("Vowel")
else:
    print("Consonant")




#q2

num = int(input("Enter a number: "))

for i in range(1, num + 1):
    if num % i == 0:
        print(i)





#q3

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

print("Addition =", num1 + num2)
print("Subtraction =", num1 - num2)
print("Multiplication =", num1 * num2)
print("Division =", num1 / num2) 



#q4

num = int(input("Enter a number: "))

for i in range(1, num + 1):
    print(i)



#q5

num = int(input("Enter a number: "))

for i in range(num, 0, -1):
    print(i)