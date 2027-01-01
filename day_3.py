
# Python Problem Solving Practice
# Topics: Lists, Sorting, Strings, Loops, Conditions, Functions

# ==========================================
# 1. Find the Largest Number in a List
# ==========================================

numbers = [10, 25, 8, 40, 15]

largest = max(numbers)

print("Largest number:", largest)


# ==========================================
# 2. Find the Smallest Number in a List
# ==========================================

smallest = min(numbers)

print("Smallest number:", smallest)


# ==========================================
# 3. Sort a List in Ascending Order
# ==========================================

sorted_numbers = sorted(numbers)

print("Ascending order:", sorted_numbers)


# ==========================================
# 4. Find the Second Largest Number
# ==========================================

unique_numbers = sorted(set(numbers))

second_largest = unique_numbers[-2]

print("Second largest:", second_largest)


# ==========================================
# 5. Reverse a List
# ==========================================

reversed_numbers = numbers[::-1]

print("Reversed list:", reversed_numbers)


# ==========================================
# 6. Find the Sum of All Numbers
# ==========================================

total = sum(numbers)

print("Sum:", total)


# ==========================================
# 7. Count Even and Odd Numbers
# ==========================================

even_count = 0
odd_count = 0

for num in numbers:
    if num % 2 == 0:
        even_count += 1
    else:
        odd_count += 1

print("Even numbers:", even_count)
print("Odd numbers:", odd_count)


# ==========================================
# 8. Remove Duplicate Elements
# ==========================================

unique_list = list(set(numbers))

print("Without duplicates:", unique_list)


# ==========================================
# 9. Find Common Elements Between Lists
# ==========================================

list1 = [1, 2, 3, 4, 5]
list2 = [3, 4, 5, 6, 7]

common = list(set(list1) & set(list2))

print("Common elements:", common)


# ==========================================
# 10. Check Whether a Number Is Prime
# ==========================================

number = 17

if number > 1:
    is_prime = True

    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            is_prime = False
            break
else:
    is_prime = False

print("Is prime:", is_prime)


# ==========================================
# 11. Reverse a String
# ==========================================

text = "Python"

reversed_text = text[::-1]

print("Reversed string:", reversed_text)


# ==========================================
# 12. Check Whether a String Is a Palindrome
# ==========================================

word = "madam"

if word == word[::-1]:
    print("Palindrome")
else:
    print("Not a palindrome")


# ==========================================
# 13. Count Vowels in a String
# ==========================================

word = "programming"

vowels = "aeiou"
count = 0

for char in word:
    if char in vowels:
        count += 1

print("Vowel count:", count)


# ==========================================
# 14. Find the Frequency of Each Element
# ==========================================

numbers = [1, 2, 2, 3, 3, 3, 4]

frequency = {}

for num in numbers:
    frequency[num] = frequency.get(num, 0) + 1

print("Frequency:", frequency)


# ==========================================
# 15. FizzBuzz
# ==========================================

for num in range(1, 21):

    if num % 3 == 0 and num % 5 == 0:
        print("FizzBuzz")

    elif num % 3 == 0:
        print("Fizz")

    elif num % 5 == 0:
        print("Buzz")

    else:
        print(num)
