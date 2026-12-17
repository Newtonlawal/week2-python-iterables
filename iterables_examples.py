# Examples for the report on other iterables in Python.
# Run with: python iterables_examples.py
# Lines that cause an error are commented out so the file runs to the end.

# ---------------- 1. TUPLES ----------------
print("---- TUPLES ----")
scores = (70, 55, 90)
print(scores[0])        # 70
print(scores[-1])       # 90
print(scores[0:2])      # (70, 55)
print(55 in scores)     # True

for s in scores:
    print(s)

a, b, c = scores
print(a, b, c)          # 70 55 90

# scores[0] = 80        # TypeError: tuples cannot be changed
# scores.append(40)     # AttributeError: tuples have no append

scores = scores + (40,)
print(scores)           # (70, 55, 90, 40)

temp = list(scores)
temp.remove(55)
scores = tuple(temp)
print(scores)           # (70, 90, 40)

nums = (3, 1, 3, 2, 3)
print(nums.count(3))    # 3
print(nums.index(2))    # 3
print(len(nums), max(nums), min(nums), sum(nums))   # 5 3 1 12
print(sorted(nums))     # [1, 2, 3, 3, 3]

# ---------------- 2. SETS ----------------
print("---- SETS ----")
scores = {70, 55, 90, 55}
print(scores)           # the second 55 is removed (order may vary)
print(set([1, 1, 2]))   # {1, 2}

# print(scores[0])      # TypeError: sets have no index positions

for s in scores:
    print(s)
print(55 in scores)     # True

scores.add(40)
scores.update([60, 80])
scores.remove(55)
scores.discard(100)     # no error even though 100 is not there
print(scores)
print(scores.pop())     # removes and shows one item
scores.clear()
print(scores)           # set()

A = {1, 2, 3, 4}
B = {3, 4, 5}
print(A | B)            # {1, 2, 3, 4, 5}
print(A & B)            # {3, 4}
print(A - B)            # {1, 2}
print(A ^ B)            # {1, 2, 5}
print({1, 2}.issubset(A))     # True
print(A.issuperset({1, 2}))   # True
print(A.isdisjoint({9}))      # True

# ---------------- 3. FROZENSETS ----------------
print("---- FROZENSETS ----")
f = frozenset([1, 2, 3, 2])
print(f)                # frozenset({1, 2, 3})
for item in f:
    print(item)
print(2 in f)           # True

# f.add(4)              # AttributeError: frozensets cannot be changed

f = f | {4}
print(f)                # frozenset({1, 2, 3, 4})

teams = {frozenset(["Ada", "Bola"]): "Team A"}
print(teams[frozenset(["Ada", "Bola"])])   # Team A

# ---------------- 4. STRINGS ----------------
print("---- STRINGS ----")
name = "Python"
print(name[0])          # P
print(name[-1])         # n
print(name[0:3])        # Pyt
print("th" in name)     # True
print(len(name))        # 6

for letter in "abc":
    print(letter)

# name[0] = "J"         # TypeError: strings cannot be changed

name = name + " rocks"
print(name)                                       # Python rocks
print("Hello World".replace("World", "Lagos"))    # Hello Lagos
print(name[0:6])                                  # Python

print("Python".upper())             # PYTHON
print("Python".lower())             # python
print("hello world".title())        # Hello World
print("  hi  ".strip())             # hi
print("70,55,90".split(","))        # ['70', '55', '90']
print("-".join(["a", "b", "c"]))    # a-b-c
print("Python".find("h"))           # 3
print("banana".count("a"))          # 3
print("Python".startswith("Py"))    # True
print("123".isdigit())              # True
