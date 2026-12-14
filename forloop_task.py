# PYTHON PROGRAMMING PRACTICE FOR LOOP, BREAK AND CONTINUE
# ================================

# PART 1: BASIC PROGRAMS USING FOR LOOP

# 1.  Print numbers from 1 to 10.
# a=10

# for i in range(a):
#     i+=1
#     print(i)

# 2.  Print numbers from 10 to 1 in reverse order.

# a=10

# for i in range(a):
#     print(a-i)

# 3.  Print all even numbers from 1 to 50.

# a=50

# for i in range(1,a+1):
#     if i % 2 ==0:
#         print(i)


# 4.  Print all odd numbers from 1 to 50.

# a=50

# for i in range(1,a+1):
#     if i % 2 !=0:
#         print(i)

# 5.  Find the sum of numbers from 1 to 10.

# a=10
# sum=0

# for i in range(1,a+1):
#     sum=sum+i
    
# print(sum)
    

# 6.  Find the sum of all even numbers from 1 to 100.

# a=100
# sum=0

# for i in range(1,a+1):
#     if i % 2 ==0:
#         sum=sum+i
#         print(sum)



# 7.  Display the multiplication table of a number entered by the user.

# num=int(input("Enter a number you want to multiply"))
# multiply=int(input("Enter how many times you want to multiply"))

# if num>0 and multiply>0 :
#     for i in range(1,multiply+1):
#      ans=num*i
#      print(ans)
# else:
#     print("Enter a valid number")    
        

# 8.  Find the factorial of a number using a for loop.

# num=int(input("Enter the a number to find the factorial"))
# factorial=1
# if num>0:
#     for i in range(num,0,-1):
#         factorial=factorial*i
#         print(factorial)
# else:
#     print("Please enter a valid number")

# 9.  Count how many digits are present in a number.

# num=int(input("Enter a number"))
# num=abs(num)
# count=0

# if num ==0:
#     count=1
# else:
#     while num > 0:
#         num=num//10
#         count+=1
# print(f"Total digits:{count}")

# 10. Find the sum of the digits of a number.

# num=int(input("Enter a number"))
# num=abs(num)
# sum=0

# for digit in str(num):
#         sum=sum+int(digit)
# print(sum)

# 11. Print each character of a string on a separate line.

# text = "python"

# for char in text:
#     print(char)


# 12. Count the number of vowels in a string.

# text=input("Enter a word:")
# count=0

# for char in text:
#     if char in "AEIOUaeiou":
#         count+=1 
# print(count)

# 13. Find the largest number in a list without using max().
# a=[10,20,30,45,60,70]
# largest=a[0]

# for num in a:
#     if num>largest:
#         largest=num
# print("The largest numis",largest)

# 14. Find the smallest number in a list without using min().
# a=[10,20,30,45,60,70]

# minimun=a[0]

# for num in a:
#     if num<minimun:
#         minimun=num
# print("The minimum number is:",minimun)

# 15. Calculate the average of numbers in a list.


# a=[10,20,30,45,60,70]
# total=0

# for num in a:
#     total+=num
# average=total/len(a)
# print("Average:",average)

# 16. Print the squares of numbers from 1 to 10.

# a=10
# square=0

# for i in range(1,a+1) :
#     square=i**2
#     print(square)

# 17. Print the cubes of numbers from 1 to 10.

# a=10
# cube=0

# for i in range(1,a+1):
#     cube=i**3
#     print(cube)

# 18. Check whether a number is prime using a for loop.

# num=int(input("Enter a num:"))

# if num <=1:
#     print("The number is not a prime number")
# else:
#     for i in range(2,num):
#         if num % i == 0:
#             print(f"{num} is not a prime number")
#             break
#     else:
#         print(f"The number {num} is a prime number")


# 19. Print all factors of a number.

# num=int(input("enter a number"))

# for i in range(1,num+1):
#     if num % i ==0:
#         print(i)

# 20. Generate the Fibonacci series for n terms using a for loop.

# n=int(input("enter a no"))
# a=0
# b=1
# for i in range(n):
#     print(a,end=" ")
#     c=a+b
#     a=b
#     b=c


# PART 2: PROGRAMS USING BREAK WITH FOR LOOP
# 21. Print numbers from 1 to 10, but stop when the number becomes 6.

# a=10

# for i in range(1,a+1):
#     if i==6:
#         break
#     print(i)

# 22. Search for the number 30 in a list. Stop searching when it is found.

# a=[10,20,25,35,30,45,50,55,65,60]

# for i in range(len(a)):
#     if a[i]==30:
#         print(f"Found 30 at index:{i}")
#         break


# 23. Ask the user to enter numbers. Stop the loop when the user enters 0.

# while True:
#     num = int(input("Please enter a number"))

#     if num==0:
#         print("stopped")
#         break
#     print(f"you have entered{num}")


# 24. Check whether a list contains a negative number. Stop when the first
#     negative number is found.

# a=[10,2,3,4,5,20,-2,-3,-4,5,-6,8,9]

# for num in a:
#     if num < 0:
#         print("negative number detected",num)
#         break
    

# 25. Print numbers from 1 to 20. Stop when a number is divisible by 7.

# a=20

# for i in range(1,a+1):
#     if i % 7 ==0:
#         print("stpped at:",i)
#         break
#     print(i)

# 26. Search for a particular character in a string. Stop when it is found.

# a=["apple","mango","banana","orange","pineapple","kiwi"]

# for i in range(len(a)):
#     if a[i]=="orange":
#         print("Found orange",i)
#         break

# 27. Check whether a number has any divisor other than 1 and itself. Use
#     break to stop as soon as a divisor is found.

# num=int(input("enter a number"))

# if num <=1:
#     print(f"num has no other divisor other than one")
# else:
#     for i in range(2,num):
#         if num % i == 0:
#             print(f"divisor  found:{i}.Stopping search")
#             break
#     else:
#         print(f"num has no other divisor other than i and itself")


# 28. Display the first number in a list that is greater than 100, then
#     stop.

# a=[20,30,60,50,400,200,30,60,100]

# for i in a:
#     if i>100:
#         print(i)
#         break

# PART 3: PROGRAMS USING CONTINUE WITH FOR LOOP
# 29. Print numbers from 1 to 10, but skip 5.

# i=1

# while i <=10:
#     if i ==5:
#         i+=1
#         continue
#     print(i)
#     i+=1


# 30. Print only odd numbers from 1 to 20 using continue.

# i=1

# while i <=20:
#     if i % 2 ==0:
#         i+=1
#         continue
#     print(i)
#     i+=1

# 31. Print only even numbers from 1 to 20 using continue.

# i=1

# while i <=20:
#     if i % 2 !=0:
#         i+=1
#         continue
#     print(i)
#     i+=1


# 32. Print all characters in a string except spaces.

# a = "Hello world"

# for i in a:
#     if i == " ":
#         continue
#     print(i)


# 33. Print all numbers from 1 to 30 except numbers divisible by 3.
# 34. From a list of numbers, print only positive numbers. Skip zero and
#     negative numbers.
# 35. From a list of names, skip names shorter than 4 characters and print
#     the remaining names.
# 36. Print the multiplication table of a number, but skip the 5th
#     multiple.
# 37. Find the sum of numbers from 1 to 20, excluding numbers divisible by
#     4.
# 38. Count the vowels in a string using continue to skip non-vowel
#     characters.
# PART 4: COMBINED BREAK AND CONTINUE
# 39. Print numbers from 1 to 20. Skip even numbers and stop when the
#     number becomes 15.

# i = 1
# while i <= 20:
#     if i >= 15:
#         break
#     if i % 2 == 0:
#         i += 1
#         continue
#     print(i)
#     i += 1


# 40. From a list, skip negative numbers and stop when the value 0 is
#     found.

# a=[10,20,30,40,-20,-30,-50,0,60,70,]
# s=[]

# for num in a:
#     if num==0:
#         break
#     elif num <0:
#         continue
#     else :
#         if num > 0:
#             s.append(num)
#     print(num)



# 41. Print numbers from 1 to 50. Skip numbers divisible by 5. Stop when
#     the number reaches 35.

# a = [10, 20, 30, 40, 20, 30, 50, 0, 60, 70]
# s = []

# for num in a:
#     if num >= 35:
#         break
#     elif num % 5 == 0:
#         continue
#     else:
#         s.append(num)
#     print(num)



# 42. Ask the user to enter 10 numbers. Skip negative values. Stop if the
#     user enters 0. Find the sum of the accepted positive numbers.

    
# total = 0
# count = 1

# while count <= 10:
#     num = int(input(f"Enter number {count}: "))
#     count += 1  # Increment before 'continue' so it doesn't get stuck

#     if num == 0:
#         break
#     elif num < 0:
#         continue
#     else:
#         total += num

# print("Sum of positive numbers:", total)



# PART 5: CHALLENGE PROGRAMS
# 43. Find the second largest number in a list using a for loop.
# 44. Check whether a string is a palindrome using a for loop.
# 45. Print all prime numbers between 1 and 100.
# 46. Find the frequency of each character in a string.
# 47. Remove duplicate values from a list without using set().

# fruits = ["apple", "mango", "orange", "kiwi", "grapes"]
# fruits2 = ["jackfruit", "pappaya", "grapes", "orange"]
# common = []

# for items1 in fruits:
#     for items2 in fruits2:
#         if items1 == items2 and items1 not in common:
#             common.append(items1)

# print(common)

# 49. Print this pattern using nested for loops:

