# ==========================================
# PYTHON PROBLEM SOLVING
# Beginner Level
# ==========================================


# 1. EVEN OR ODD

n = int(input("Enter a number: "))

if n % 2 == 0:
    print("Even")
else:
    print("Odd")


# ==========================================
# 2. LARGEST OF THREE NUMBERS
# ==========================================

a, b, c = map(int, input("Enter three numbers: ").split())

if a > b and a > c:
    print(a)
elif b > c:
    print(b)
else:
    print(c)


# Alternative: Using a loop

numbers = [10, 25, 15]
largest = numbers[0]

for n in numbers:
    if n > largest:
        largest = n

print(largest)


# ==========================================
# 3. SUM OF NUMBERS FROM 1 TO N
# ==========================================

n = int(input("Enter N: "))
total = 0

for i in range(1, n + 1):
    total += i

print(total)


# Alternative: Using sum()

n = int(input("Enter N: "))
print(sum(range(1, n + 1)))


# ==========================================
# 4. COUNT VOWELS IN A STRING
# ==========================================

s = input("Enter a string: ")
count = 0

for char in s.lower():
    if char in "aeiou":
        count += 1

print(count)


# Alternative: Using sum()

s = input("Enter a string: ").lower()
count = sum(1 for char in s if char in "aeiou")

print(count)


# ==========================================
# 5. REVERSE A STRING
# ==========================================

s = input("Enter a string: ")
reversed_s = ""

for i in range(len(s) - 1, -1, -1):
    reversed_s += s[i]

print(reversed_s)


# Alternative: Using slicing

s = input("Enter a string: ")
print(s[::-1])


# ==========================================
# 6. SECOND-LARGEST DISTINCT NUMBER
# ==========================================

numbers = [10, 20, 4, 45, 99]

first = None
second = None

for n in numbers:

    if first is None or n > first:
        second = first
        first = n

    elif n != first and (second is None or n > second):
        second = n

print(second)


# Alternative: Using sorted() and set()

numbers = [10, 20, 4, 45, 99]

unique_numbers = sorted(set(numbers))

if len(unique_numbers) >= 2:
    print(unique_numbers[-2])
else:
    print(None)


# ==========================================
# 7. SECOND-SMALLEST DISTINCT NUMBER
# ==========================================

numbers = [10, 20, 4, 45, 99]

unique_numbers = sorted(set(numbers))

if len(unique_numbers) >= 2:
    print(unique_numbers[1])
else:
    print(None)