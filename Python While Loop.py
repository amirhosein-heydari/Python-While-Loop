numbers = [12, 7, 5, 64, 14, 9, 20]

even_sum = 0
odd_sum = 0

for num in numbers:   
    if num % 2 == 0:
        even_sum += num
    else:
        odd_sum += num

print("Sum of even numbers:", even_sum)
print("Sum of odd numbers:", odd_sum)



#-----------------------------------------------------------------------------------------------------




numbers = [12, 7, 5, 64, 14, 9, 20]

smallest = numbers[0]

i = 1  
while i < len(numbers):
    if numbers[i] < smallest:
        smallest = numbers[i]
    i += 1

print("The smallest number is:", smallest)



#-------------------------------------------------------------------------------------------------------




text = "Hello World"

reversed_text = ""
i = len(text) - 1  

while i >= 0:
    reversed_text += text[i]
    i -= 1

print("Reversed string:", reversed_text)



#------------------------------------------------------------------------------------------------------



num = 5  
factorial = 1

i = 1
while i <= num:
    factorial *= i
    i += 1

print("Factorial of", num, "is:", factorial)







#-------------------------------------------------------------------------------------------------------




num = 17  # number to check
is_prime = True

i = 2
while i < num:
    if num % i == 0:
        is_prime = False
        break
    i += 1

if is_prime and num > 1:
    print(num, "is a prime number")
else:
    print(num, "is not a prime number")






#---------------------------------------------------------------------------------------------------------









import random

secret_number = random.randint(1, 20)  # generate a number between 1 and 20
guess = None

while guess != secret_number:
    guess = int(input("Guess a number between 1 and 20: "))
    if guess < secret_number:
        print("Too low! Try again.")
    elif guess > secret_number:
        print("Too high! Try again.")
    else:
        print("Congratulations! You guessed the number.")



#---------------------------------------------------------------------------------------------------------





num = 12345  
total = 0

while num > 0:
    digit = num % 10      
    total += digit        
    num = num // 10       

print("Sum of digits is:", total)





