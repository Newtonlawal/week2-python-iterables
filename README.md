# Other iterables in Python: tuples, sets, frozensets and strings

An iterable is any object in Python that can give you its items one at a time, for example in a for loop. In class we covered lists, dictionaries and range. This report covers four other iterables: **tuples, sets, frozensets and strings**. For each one it explains:

1. how to access the data stored in it,
2. how to add new data and remove old data, and
3. the views and methods that can be used on it.

All the examples can be run from [`iterables_examples.py`](iterables_examples.py).

---

## 1. Tuples

A tuple is like a list, but it cannot be changed after it is created (it is *immutable*). Tuples use round brackets, and the items are separated by commas.

```python
scores = (70, 55, 90)
single = (5,)   # a tuple with one item needs a comma; (5) is just the number 5
```

### Accessing the data

Tuples are ordered, so every item has an index position starting from 0, just like a list.

```python
print(scores[0])     # 70  (first item)
print(scores[-1])    # 90  (last item, negative index)
print(scores[0:2])   # (70, 55)  slicing returns a new tuple
print(55 in scores)  # True

for s in scores:     # looping through a tuple
    print(s)

a, b, c = scores     # unpacking: a = 70, b = 55, c = 90
```

### Adding and removing data

Because a tuple is immutable, you cannot add, change or remove items. It has no `append()`, `insert()` or `pop()`.

```python
scores[0] = 80       # TypeError: 'tuple' object does not support item assignment
scores.append(40)    # AttributeError: 'tuple' object has no attribute 'append'
```

To get a tuple with different items, you make a new tuple:

```python
scores = scores + (40,)     # (70, 55, 90, 40)  joins two tuples

temp = list(scores)         # change it to a list
temp.remove(55)             # remove from the list
scores = tuple(temp)        # change it back: (70, 90, 40)
```

You can delete the whole tuple with `del scores`.

### Methods and functions

Tuples have only two methods:

| Method | What it does | Example with `nums = (3, 1, 3, 2, 3)` |
| --- | --- | --- |
| `count(x)` | Counts how many times x appears | `nums.count(3)` gives 3 |
| `index(x)` | Gives the index position of the first x | `nums.index(2)` gives 3 |

Built-in functions also work on tuples: `len(nums)` gives 5, `max(nums)` gives 3, `min(nums)` gives 1, `sum(nums)` gives 12, and `sorted(nums)` gives the list `[1, 2, 3, 3, 3]`.

**When to use a tuple:** for data that should not change, such as the days of the week or a point's coordinates `(x, y)`.

---

## 2. Sets

A set is a collection of **unique** items with **no order**. Sets use curly brackets, and any repeated item is removed automatically.

```python
scores = {70, 55, 90, 55}
print(scores)          # {90, 70, 55}  the second 55 is removed

empty = set()          # an empty set; {} on its own makes an empty dictionary
nums = set([1, 1, 2])  # {1, 2}  turns a list into a set, removing duplicates
```

### Accessing the data

A set has no order, so its items have **no index positions**. Indexing and slicing do not work. The order items print in can also change.

```python
print(scores[0])       # TypeError: 'set' object is not subscriptable
```

The two ways to get data from a set are looping through it and checking membership with `in`:

```python
for s in scores:
    print(s)

print(55 in scores)    # True
```

### Adding and removing data

Unlike tuples, sets can be changed (they are *mutable*).

| Method | What it does | Example |
| --- | --- | --- |
| `add(x)` | Adds one item | `scores.add(40)` |
| `update([...])` | Adds several items | `scores.update([60, 80])` |
| `remove(x)` | Removes x; gives a `KeyError` if x is not there | `scores.remove(55)` |
| `discard(x)` | Removes x; does nothing if x is not there | `scores.discard(100)` |
| `pop()` | Removes and returns a random item | `scores.pop()` |
| `clear()` | Removes every item | `scores.clear()` |

Adding an item that is already in the set changes nothing, because items must be unique.

### Methods and set operations

Sets can be compared like the sets in mathematics. Using `A = {1, 2, 3, 4}` and `B = {3, 4, 5}`:

| Operation | Symbol | Method | Result |
| --- | --- | --- | --- |
| Union: everything in A or B | `A \| B` | `A.union(B)` | `{1, 2, 3, 4, 5}` |
| Intersection: items in both | `A & B` | `A.intersection(B)` | `{3, 4}` |
| Difference: in A but not B | `A - B` | `A.difference(B)` | `{1, 2}` |
| Symmetric difference: in one but not both | `A ^ B` | `A.symmetric_difference(B)` | `{1, 2, 5}` |

Other useful methods:

- `{1, 2}.issubset(A)` gives `True`, because every item of `{1, 2}` is in A.
- `A.issuperset({1, 2})` gives `True`, because A contains all of `{1, 2}`.
- `A.isdisjoint({9})` gives `True`, because the two sets share no items.
- `A.copy()` makes a separate copy of the set.
- `len(A)`, `max(A)`, `min(A)` and `sum(A)` also work.

**When to use a set:** to remove duplicates from a list, or to quickly check whether something exists, such as which students attended both of two classes.

---

## 3. Frozensets

A frozenset is a set that cannot be changed. It is to a set what a tuple is to a list. You create one with the `frozenset()` function.

```python
f = frozenset([1, 2, 3, 2])
print(f)               # frozenset({1, 2, 3})  duplicates removed, like a set
```

### Accessing the data

Access works the same way as a set: no index positions, so you loop through it or check membership with `in`.

```python
for item in f:
    print(item)

print(2 in f)          # True
```

### Adding and removing data

A frozenset is immutable, so it has no `add()`, `remove()`, `discard()`, `pop()` or `clear()`.

```python
f.add(4)               # AttributeError: 'frozenset' object has no attribute 'add'
```

To get one with different items, you make a new frozenset, for example with a set operation:

```python
f = f | {4}            # frozenset({1, 2, 3, 4})
```

### Methods

A frozenset has all the set methods that do not change the set: `union()`, `intersection()`, `difference()`, `symmetric_difference()`, `issubset()`, `issuperset()`, `isdisjoint()` and `copy()`. The symbols `|`, `&`, `-` and `^` also work.

**When to use a frozenset:** when you need a set that must not change, or as a dictionary key. A normal set cannot be a dictionary key, but a frozenset can:

```python
teams = {frozenset(["Ada", "Bola"]): "Team A"}   # works
teams = {{"Ada", "Bola"}: "Team A"}             # TypeError: unhashable type: 'set'
```

---

## 4. Strings

A string is text inside quotes. It is an iterable because Python can give you its characters one at a time. Strings are ordered and immutable.

```python
name = "Python"
```

### Accessing the data

Every character has an index position starting from 0, so strings work like lists for reading.

```python
print(name[0])         # P
print(name[-1])        # n  (last character)
print(name[0:3])       # Pyt  (slicing returns a new string)
print("th" in name)    # True
print(len(name))       # 6

for letter in "abc":   # prints a, then b, then c
    print(letter)
```

### Adding and removing data

A string cannot be changed in place:

```python
name[0] = "J"          # TypeError: 'str' object does not support item assignment
```

Instead, you build a new string and store it:

```python
name = name + " rocks"                              # adding with +: "Python rocks"
greeting = "Hello World".replace("World", "Lagos")  # "Hello Lagos"
short = name[0:6]                                   # removing by slicing: "Python"
```

### Methods

Strings have many methods. Each one returns a new string or a result; the original string is not changed.

| Method | What it does | Example | Result |
| --- | --- | --- | --- |
| `upper()` | All capital letters | `"Python".upper()` | `"PYTHON"` |
| `lower()` | All small letters | `"Python".lower()` | `"python"` |
| `title()` | Capital first letter of each word | `"hello world".title()` | `"Hello World"` |
| `strip()` | Removes spaces at both ends | `"  hi  ".strip()` | `"hi"` |
| `replace(a, b)` | Swaps a for b | `"Hello World".replace("World", "Lagos")` | `"Hello Lagos"` |
| `split(sep)` | Breaks into a list | `"70,55,90".split(",")` | `['70', '55', '90']` |
| `join(list)` | Joins a list into one string | `"-".join(["a", "b", "c"])` | `"a-b-c"` |
| `find(x)` | Index of x, or -1 if not found | `"Python".find("h")` | `3` |
| `count(x)` | How many times x appears | `"banana".count("a")` | `3` |
| `startswith(x)` | Checks the start | `"Python".startswith("Py")` | `True` |
| `isdigit()` | Checks if all characters are digits | `"123".isdigit()` | `True` |

**When to use a string:** for any text, such as names, messages and anything a user types with `input()`.

---

## 5. How the iterables differ

The main differences are whether the items keep their order, whether you can change them, and whether repeated items are allowed. Lists and dictionaries, covered in class, are included for comparison.

| Iterable | Example | Ordered (has index)? | Can be changed? | Duplicates allowed? | How you get an item |
| --- | --- | --- | --- | --- | --- |
| Tuple | `(70, 55, 90)` | Yes | No | Yes | Index: `t[0]` |
| Set | `{70, 55, 90}` | No | Yes | No | Loop or `in` |
| Frozenset | `frozenset([70, 55])` | No | No | No | Loop or `in` |
| String | `"Python"` | Yes | No | Yes | Index: `s[0]` |
| List (in class) | `[70, 55, 90]` | Yes | Yes | Yes | Index: `l[0]` |
| Dictionary (in class) | `{"Ada": 70}` | Keeps insertion order | Yes | Keys no, values yes | Key: `d["Ada"]` |

In short: a **tuple** is a list that cannot change; a **set** is an unordered collection with no duplicates; a **frozenset** is a set that cannot change; and a **string** is an unchangeable sequence of characters.

---

## Conclusion

Python has more iterables than lists and dictionaries, and each suits a different job. Use a tuple for fixed, ordered data, a set to remove duplicates or compare groups, a frozenset for a set that must not change, and a string for text. All of them can be used in a for loop and with `in` and `len()`.

## Further reading

- [Python tutorial: Tuples and Sequences](https://docs.python.org/3/tutorial/datastructures.html#tuples-and-sequences)
- [Python tutorial: Sets](https://docs.python.org/3/tutorial/datastructures.html#sets)
- [Python docs: Set types (set and frozenset)](https://docs.python.org/3/library/stdtypes.html#set-types-set-frozenset)
- [Python docs: String methods](https://docs.python.org/3/library/stdtypes.html#string-methods)
