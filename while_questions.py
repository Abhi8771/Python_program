# i=1
# while i<=10:
#     print(i)
#     i+=1



# i=10
# while i>0:
#     print(i)
#     i-=1

# i=1
# while i<=50:
#     if i % 2 == 0:
#         print(i)
#     i+=1

# i=1
# while i<=50:
#     if i % 2 != 0:
#         print(i)
#     i+=1

# i=1
# while i<=100:
#     print(i)
#     i+=1

i=5

# while i<=100:
#     num=5
#     print("5","*",i,num*i)
#     i+=1

# i=10
# while i<=100:
#     num=10
#     print("10","*",i,"=",num*i)
#     i+=1

# i=20
# while i>=1:
#     print(i)
#     i-=1

# i=1
# while i <=10:
#     print(i)
#     i+=1

# i=2
# count=1
# while count<=20:
#     i+=1
#     if i % 2 ==0:
#         print(i)
        
#     count+=1

# i= 2
# count=1
# while count<=20:
#     print(i)
#     i +=2
#     count +=1

# sum and counting programs==============================================

# i=1
# sum=0
# while i<=10:
#     sum= sum+i
#     print(sum)
#     i+=1


# n = int(input("Enter a number: "))
# i = 1
# total = 0

# while i <= n:
#     total += i
#     print("Sum:", total)
#     i += 1


# i=1
# sum=0
# while i <=100:
#     if i%2==0:
#         sum= sum+i
#     i+=1
# print(sum)

# # Write a program to find the sum of all odd numbers from 1 to 100.

# i=1
# sum=0
# while i <=100:
#     if i % 2 != 0:
#         sum = sum + i
#     i+=1
# print(sum)

# Write a program to count how many numbers are between 1 and 100.
# i = 1
# count = 0

# while i <= 100:
#     count += 1
#     i += 1

# print(count)

# Write a program to count the number of even numbers between 1 and 50.

# i=1
# count =0

# while i<= 50:
#     if i % 2 == 0:
#         count+=1
#     i+=1
# print(count)

# Write a program to count the number of odd numbers between 1 and 50.

# i=1
# count=0
# while i<=50:
#     if i % 2 != 0:
#         count+=1
#     i+=1
# print(count)

# Write a program to calculate the average of numbers from 1 to N.

# n = int(input("Enter a number"))
# i = 1
# total = 0

# while i <= n:
#     total += i
#     i += 1

# average = total / n
# print(average)

# Write a program to find the sum of multiples of 5 between 1 and 100.
# i=1
# sum=0

# while i<=100:
#     if i%5 ==0:
#         sum=sum+i 
#     i+=1
# print(sum)

# Write a program to calculate the sum of squares of numbers from 1 to N.

# i=1
# sum=0
# n=int(input("enter a number"))

# while i<=n:
#     sum+=i**2
#     i+=1
# print(sum)

# Write a program to display the multiplication table of a given number.

# i=1
# num=int(input("Enter a number"))

# while i<=10:
#     result=num*i
#     print(result)
#     i+=1

# Write a program to calculate the factorial of a given number.


# Write a program to print the squares of numbers from 1 to 10.

# i=1

# while i <=10:
#     square= i**2
#     print(square)
#     i+=1

# Write a program to print the cubes of numbers from 1 to 10.

# i=1

# while i<=10:
#     result=i**3
#     print(result)
# #     i+=1

# # Write a program to find the sum of the first N natural numbers.
# n = int(input("Enter a positive integer: "))

# if n > 0:
#     total = 0
#     count = 1
    
#     while count <= n:
#         total += count
#         count += 1
        
#     print(f"The sum of the first {n} natural numbers is: {total}")
# else:
#     print("Please enter a positive integer.")


# # Write a program to find the product of numbers from 1 to N.

# i = 1
# n = int(input("Enter a number: "))
# product = 1

# while i <= n:
#     product = product * i
#     i += 1

# print("Product:", product)


# Write a program to find the sum of digits of a given number.


# Write a program to reverse a given number.




# Write a program to count the number of digits in a given number.
# n=int(input("enter a number"))
# count=0

# if n==0:
#     count=1
# else:
#     n=abs(n)
#     while n > 0:
#         n = n // 10
#         count+=1
# print("number of digits:", count)

# Write a program to check whether a given number is a palindrome.
# n = int(input("Enter a number: "))
# temp = n
# rev = 0

# while n > 0:
#     digit = n % 10
#     rev = (rev * 10) + digit
#     n = n // 10

# if temp == rev:
#     print(temp, "is a palindrome number")
# else:
#     print(temp, "is not a palindrome number")

# # Write a program to check whether a given number is an Armstrong number.
# n = int(input("Enter a number: "))
# temp = n
# digits = len(str(n))  
# total = 0

# while n > 0:
#     digit = n % 10
#     total = total + (digit ** digits) 
#     n = n // 10

# if temp == total:
#     print(temp, "is an Armstrong number")
# else:
#     print(temp, "is not an Armstrong number")

# Write a program to check whether a given number is a prime number.
# Write a program to print all prime numbers between 1 and 100.
# Write a program to check whether a given number is a perfect number.
# Write a program to find the largest digit in a given number.
# Write a program to find the smallest digit in a given number.
# Write a program to count the number of even digits and odd digits in a given number.

# n=int(input("Enter a number"))
# even_count=0
# odd_count=0

# while n>0:
#     digit= n%10
#     if digit % 2==0:
#         even_count+=1
#     else:
#         odd_count+=1
#     n=n // 10

# print("Even digits:",even_count)
# print("Odd digits:", odd_count)

# Write a program to find the product of digits of a given number.
# Write a program to check whether a given number is a strong number.
# Write a program to create a simple ATM menu using a while loop. The user should be able to check balance, deposit money, withdraw money, and exit.
# balance = 1000
# while True:
#     print("ATM Menu")
#     print("1.Check balance")
#     print("2.Deposit cash")
#     print("3.Withdraw cash")
#     print("4.Exit Menu")

#     choice =input("Enter your choice(1-4)")
#     if choice=="1":
#         print("Your current balance is:",balance)
#     elif choice=="2":
#         amount=float(input("Enter the amount you wish to deposit"))
#         if amount>0:
#             balance=balance+amount
#             print("deposited amount:",amount)
#             print("Your current balance is:",balance)
#         else:
#             print("Please enter a valid amount")
#     elif choice=="3":
#         amount=float(input("Please enter a amount you wish to withdraw"))
#         if amount > balance:
#             print("You have insufficient balance")
#         elif amount <=0:
#             print("Please enter a valid amount")
#         else:
#             balance=balance-amount
#             print("Withdrawn amount:",amount)
#             print("Your current balance is:",balance)
#     elif choice=="4":
#         print("Thank you for using this ATM")
#         break
# Write a program to create a simple login system. Allow the user to enter a password until the correct password is entered.
# correct_password = "python123"
# entered_password = ""
# while entered_password != correct_password:
#     entered_password = input("Enter password: ")
    
#     if entered_password != correct_password:
#         print("Incorrect password. Try again.")

# print("Login successful! Welcome.")

# Write a program to ask the user to enter numbers continuously and calculate their sum. Stop when the user enters 0.
# total =0

# while True:
#     num=float(input("Enter a number"))

#     if num <=0:
#         break
#     total+=num
#     print("Total sum:",total)


# Write a program to create a number guessing game. The user should continue guessing until they find the correct number.
# secret_number = 30
# guess=0
# attempts=0

# print("Guess the number im thinking")

# while guess!=secret_number:
#     guess=int(input("please enter the secret number"))
#     attempts+=1

#     if guess<secret_number:
#         print("Ohh too low, guess again")
#     elif guess>secret_number:
#         print("ohh too high,guess again")
#     else:
#         print(f"yay you got it in {attempts} attempts")

# Write a program to display a menu-driven calculator that performs addition, subtraction, multiplication, and division until the user chooses to exit.

# while True:
#     print("please choose the calculation you want to do")
#     print("1.Addition")
#     print("2.Multiplication")
#     print("3.Substraction")
#     print("4.Division")
#     print("5.Exit")

#     choice=input("Enter what calculation you want to do:")

#     if choice=="5":
#         print("Exiting calculator")
#         break
#     if choice in("1","2","3","4"):
#         num1=float(input("please enter your first number"))
#         num2=float(input("please enter your second number"))

#         if  choice=="1":
#             print("Result:",num1 + num2)
#         elif choice=="2":
#             print("Result:",num1 * num2)
#         elif choice=="3":
#             print("Result:",num1 - num2)
#         elif choice=="4":
#             if num2==0:
#                 print("number cannot be divided by 0!")
#             else:
#                 print("Result:",num1 / num2)
#     else:
#         print("Invalid choice")
# Write a program to accept marks of students continuously and calculate the total marks. Stop when the user enters -1.

# while True:
#     mark = float(input("Enter student mark: "))
    
#     if mark == -1:
#         break  
#     total_marks += mark

# print("Total marks:", total_marks)


# Write a program to accept numbers from the user until a negative number is entered and count how many positive numbers were entered.

# total_positive_number=0
# count=0

# while True:
#     num=float(input("Enter a number"))
#     if num == -1:
        
#         break
#     count+=1
#     total_positive_number+=num
# print("Total positive number:",total_positive_number)
# print("Total count of positive number:",count)

# Write a program to simulate a ticket booking system where the user can book tickets until the available tickets become zero.
# total_seats_available = 20
# booked_seats = 0

# while total_seats_available > 0:
#     print("Seats available:", total_seats_available)
#     seats = int(input("Enter how many seats you wish to book: "))

#     if seats <= 0:
#         print("Please select at least 1 seat.")
#     elif seats <= total_seats_available:
#         total_seats_available -= seats  
#         booked_seats += seats           
#         print("Number of seats booked:", seats)
#         print("Total booked so far:", booked_seats)
#     else:
#         print("Not enough seats available! Only", total_seats_available, "left.")

# print("All seats are booked! House full.")

# Write a program to accept a number and repeatedly divide it by 2 until it becomes less than or equal to 1. Display each result.

# num = float(input("Enter a number: "))

# while True:
#     num = num / 2
#     print(num)
#     if num <= 1:
#         break


# Write a program to generate the Fibonacci series up to N terms using a while loop.