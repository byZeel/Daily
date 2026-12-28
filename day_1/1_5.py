age = 25                  # int
price = 99.5              # float
name = "Zeel"             # str
is_active = True          # bool
complex_num = 2 + 3j      # complex

x = int("10")             # 10
y = float(5)              # 5.0
z = str(123)              # "123"
b = bool(0)               # False; bool(1) -> True
print(type(age), isinstance(age, int))  # <class 'int'> True

s = "Hello, World"
print(s[0], s[-1])               # H, d
print(s[0:5])                    # Hello
print(s[::-1])                   # dlroW ,olleH
print(len(s))                    # 12
print(s.lower(), s.upper())      # hello, world  HELLO, WORLD
print(s.strip())                 # remove whitespace
print(s.replace("World", "Zeel"))
print(s.split(","))              # ['Hello', ' World']
print("-".join(["a", "b", "c"])) # a-b-c
print(s.find("World"))           # 7
print(s.count("l"))              # 3
print("World" in s)              # True
print(s.startswith("Hello"), s.endswith("!"))
print(s.title(), s.capitalize())
print(f"{name} is {age}")        # f-string
print("{:.2f}".format(3.14159))  # 3.14
print("%s is %d" % ("Zeel", 25))
print(s.encode("utf-8"))         # bytes

# LIST (mutable, ordered)
a = [1, 2, 3]
a.append(4); a.extend([5, 6]); a.insert(0, 0)
a.remove(3); popped = a.pop(); del a[0]
a.sort(); a.reverse(); a.sort(reverse=True)
print(a.index(4), a.count(2))
print(a[1:4], a[::-1])
b = [x * 2 for x in a if x % 2 == 0]  # comprehension

# TUPLE (immutable, hashable)
t = (1, 2, 3)
single = (1,)          # comma needed
x, y, z = t            # unpacking
a, *rest = [1, 2, 3, 4]  # a=1, rest=[2,3,4]

# SET (unique, unordered)
s1 = {1, 2, 3}
s1.add(4); s1.discard(2)
s2 = {3, 4, 5}
print(s1 | s2, s1 & s2, s1 - s2, s1 ^ s2)  # union, intersection, diff, symdiff

# DICT (key-value)
d = {"a": 1, "b": 2}
d["c"] = 3
print(d.get("z", 0))           # safe access with default
print(d.keys(), d.values(), d.items())
d.update({"d": 4})
val = d.pop("a")               # remove and return
d2 = {k: v * 2 for k, v in d.items()}
nested = {"user": {"name": "Zeel"}}
print(nested["user"]["name"])

import copy
a = [[1, 2], [3, 4]]
b = a                  # same reference
c = a.copy()           # shallow copy (inner lists shared)
d = copy.deepcopy(a)   # deep copy (fully independent)
a[0].append(99)
print(b, c, d)

a = [1, 2]
b = [1, 2]
print(a == b)   # True (values equal)
print(a is b)   # False (different memory)

x = 10
if x > 10:
    pass
elif x == 10:
    pass
else:
    pass

# Ternary
status = "big" if x > 5 else "small"

# Match-case (Python 3.10+)
cmd = "start"
match cmd:
    case "start": print("Starting")
    case "stop" | "exit": print("Stopping")
    case _: print("Unknown")

# Loops
for i in range(0, 10, 2):      # 0,2,4,6,8
    continue
for i, val in enumerate(["a", "b"]):
    print(i, val)
for a, b in zip([1, 2], ["x", "y"]):
    print(a, b)

i = 0
while i < 3:
    i += 1
else:
    print("while-else runs if no break")

# for-else
for n in [1, 2, 3]:
    if n == 5:
        break
else:
    print("not found")

def func(a, b=2, *args, **kwargs):
    return a + b + sum(args) + sum(kwargs.values())

print(func(1, 3, 4, 5, x=10))

# Keyword-only args
def kw_only(a, *, b):
    return a + b

# Returning multiple values (tuple)
def min_max(nums):
    return min(nums), max(nums)

# Lambda
square = lambda x: x * x
nums = [1, 2, 3, 4]
evens = list(filter(lambda x: x % 2 == 0, nums))
squares = list(map(lambda x: x * x, nums))
from functools import reduce
total = reduce(lambda a, b: a + b, nums)

# Scope: local -> enclosing -> global -> built-in
counter = 0
def increment():
    global counter
    counter += 1

def outer():
    count = 0
    def inner():
        nonlocal count
        count += 1
        return count
    return inner

c = outer()
print(c(), c())  # 1, 2 (closure remembers state)

def bad(items=[]):      # WRONG: shared list across calls
    items.append(1)
    return items

def good(items=None):   # CORRECT
    if items is None:
        items = []
    items.append(1)
    return items
