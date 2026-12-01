# Mutability and Immutability in Python

A practical guide to understanding mutable and immutable objects,
variable references, object identity, copying, and common pitfalls in
Python.

------------------------------------------------------------------------

## Table of Contents

1.  [Learning Objectives](#learning-objectives)
2.  [The Core Idea](#the-core-idea)
3.  [Mutable Objects](#mutable-objects)
4.  [Immutable Objects](#immutable-objects)
5.  [Variables, References, and
    Objects](#variables-references-and-objects)
6.  [Equality vs. Identity](#equality-vs-identity)
7.  [Aliasing: Multiple Names for One
    Object](#aliasing-multiple-names-for-one-object)
8.  [Copying Objects](#copying-objects)
    -   [Assignment](#assignment-is-not-copying)
    -   [Shallow Copy](#shallow-copy)
    -   [Deep Copy](#deep-copy)
9.  [Tuples and Nested Mutability](#tuples-and-nested-mutability)
10. [Function Arguments and
    Mutability](#function-arguments-and-mutability)
11. [Mutable Default Argument
    Pitfall](#mutable-default-argument-pitfall)
12. [Common Mistakes and How to Avoid
    Them](#common-mistakes-and-how-to-avoid-them)
13. [Best Practices](#best-practices)
14. [Quick Reference](#quick-reference)
15. [Practice Exercises](#practice-exercises)
16. [Exercise Answers](#exercise-answers)
17. [Summary](#summary)

------------------------------------------------------------------------

## Learning Objectives

After studying this guide, you should be able to:

-   Explain what mutability and immutability mean.
-   Identify common mutable and immutable built-in types.
-   Explain how Python variables refer to objects.
-   Distinguish equality (`==`) from identity (`is`).
-   Recognize aliasing and understand why changes can appear through
    multiple variables.
-   Choose between assignment, shallow copying, and deep copying.
-   Explain why a tuple can contain a mutable object.
-   Understand how mutable objects behave when passed to functions.
-   Avoid common bugs involving mutable default arguments and shared
    nested data.

## The Core Idea

**Mutability** describes whether an object's state or contents can be
changed after that object has been created.

-   A **mutable object** can be changed in place.
-   An **immutable object** cannot be changed in place after creation.

This distinction applies to objects, not to variable names.

A variable is a name that refers to an object. A variable can be
assigned to a different object, whether the object it previously
referred to was mutable or immutable.

For example:

``` python
# A list is mutable.
numbers = [1, 2, 3]
numbers[0] = 100
print(numbers)  # [100, 2, 3]

# A string is immutable.
message = "hello"
# message[0] = "H"  # TypeError

# Rebinding the variable is allowed.
message = "Hello"
print(message)  # Hello
```

The last assignment does not modify the original string. It makes
`message` refer to another string object.

## Mutable Objects

A mutable object allows its contents or state to be changed after
creation, without requiring the variable to be assigned to a replacement
object.

Common mutable built-in types include:

  -----------------------------------------------------------------------
  Type                    Example                 Typical in-place
                                                  changes
  ----------------------- ----------------------- -----------------------
  `list`                  `[1, 2, 3]`             Add, remove, or replace
                                                  elements

  `dict`                  `{"name": "Ava"}`       Add, remove, or update
                                                  key-value pairs

  `set`                   `{1, 2, 3}`             Add or remove elements

  `bytearray`             `bytearray(b"abc")`     Replace bytes

  Most custom class       `Person()`              Change writable
  instances                                       attributes
  -----------------------------------------------------------------------

### Mutable list example

``` python
colors = ["red", "green", "blue"]

colors.append("yellow")
colors[0] = "black"
colors.remove("green")

print(colors)
# ['black', 'blue', 'yellow']
```

The list is changed in place.

### Mutable dictionary example

``` python
person = {
    "name": "Ava",
    "age": 25,
}

person["age"] = 26
person["city"] = "Dhaka"

print(person)
# {'name': 'Ava', 'age': 26, 'city': 'Dhaka'}
```

### Mutable set example

``` python
skills = {"Python", "SQL"}

skills.add("Git")
skills.discard("SQL")

print(skills)
# {'Python', 'Git'}  (set display order may vary)
```

### In-place mutation versus rebinding

These operations are different:

``` python
items = [1, 2]

# Mutates the existing list.
items.append(3)

# Rebinds the name to a new list.
items = [10, 20, 30]
```

Mutation changes an object's state. Rebinding changes which object a
name refers to.

## Immutable Objects

An immutable object cannot have its own value or contents changed after
creation. Operations that appear to modify an immutable object instead
produce a new object or return a value.

Common immutable built-in types include:

  Type          Example
  ------------- ---------------------
  `int`         `42`
  `float`       `3.14`
  `bool`        `True`
  `str`         `"Python"`
  `tuple`       `(1, 2, 3)`
  `frozenset`   `frozenset({1, 2})`
  `bytes`       `b"hello"`
  `range`       `range(5)`

### String example

``` python
language = "python"

# Strings do not support item assignment.
# language[0] = "P"  # TypeError

# This creates a new string and rebinds the name.
language = "P" + language[1:]

print(language)
# Python
```

### Integer example

``` python
score = 10
score = score + 5

print(score)
# 15
```

The integer `10` was not changed into `15`. The expression produced the
integer value `15`, and `score` was rebound to it.

### Tuple example

``` python
coordinates = (10, 20)

# coordinates[0] = 15  # TypeError
coordinates = (15, 20)  # Rebind to a new tuple

print(coordinates)
# (15, 20)
```

A tuple's element references cannot be replaced, although an object
stored inside a tuple may itself be mutable. See [Tuples and Nested
Mutability](#tuples-and-nested-mutability).

## Variables, References, and Objects

Python variables are names bound to objects. It is useful to think of a
variable as a label or reference, rather than as a box that permanently
contains a value.

``` python
first = [10, 20, 30]
second = first

second.append(40)

print(first)   # [10, 20, 30, 40]
print(second)  # [10, 20, 30, 40]
```

Both names refer to the same list object. Mutating that object through
either name is visible through the other name.

Conceptually:

``` text
first  ──┐
         ├────> [10, 20, 30, 40]
second ──┘
```

You can inspect an object's identity with `id()`:

``` python
first = [1, 2, 3]
second = first

print(id(first))
print(id(second))
print(id(first) == id(second))  # True
```

`id()` returns an identity value that is unique and constant for an
object's lifetime. Its exact numeric value is implementation-dependent;
do not rely on it as a memory address.

## Equality vs. Identity

Python has two different concepts:

-   `==` checks whether two objects compare equal in value.
-   `is` checks whether two references point to the exact same object.

``` python
a = [1, 2, 3]
b = [1, 2, 3]
c = a

print(a == b)  # True: equal contents
print(a is b)  # False: different list objects

print(a == c)  # True
print(a is c)  # True: same object
```

Use `==` for value comparisons in normal application code.

Use `is` when identity is what matters, especially when checking a
singleton such as `None`:

``` python
result = None

if result is None:
    print("No result")
```

Do not use `is` to compare strings or numbers by value. Any apparent
success can depend on implementation details such as object reuse or
interning.

## Aliasing: Multiple Names for One Object

**Aliasing** occurs when more than one variable refers to the same
object.

Aliasing is not automatically wrong. It is often useful, but it can
cause surprising changes when the shared object is mutable.

``` python
original = {"items": [1, 2]}
alias = original

alias["items"].append(3)

print(original)
# {'items': [1, 2, 3]}
```

The dictionary and its nested list are shared.

If independent data is required, create an appropriate copy rather than
simply assigning another name.

## Copying Objects

There are three ideas to distinguish:

1.  Assignment creates another binding to an object; it does not copy
    the object.
2.  A shallow copy creates a new outer object but reuses references to
    nested objects.
3.  A deep copy recursively copies nested objects, subject to the
    behavior of the objects being copied.

### Assignment Is Not Copying

``` python
a = [1, 2, 3]
b = a

b.append(4)

print(a)  # [1, 2, 3, 4]
print(b)  # [1, 2, 3, 4]
```

`a` and `b` are two names for the same list.

### Shallow Copy

A shallow copy creates a new outer container. References to objects
inside that container are copied, not the nested objects themselves.

Common ways to make a shallow copy include:

``` python
numbers = [1, 2, 3]

copy_one = numbers.copy()
copy_two = numbers[:]

import copy
copy_three = copy.copy(numbers)
```

For a flat list, changing the copied list does not change the original
list:

``` python
original = [10, 20, 30]
copied = original.copy()

copied.append(40)

print(original)  # [10, 20, 30]
print(copied)    # [10, 20, 30, 40]
print(original is copied)  # False
```

But nested objects remain shared:

``` python
original = [[1, 2], [3, 4]]
copied = original.copy()

copied.append([5, 6])  # Only the copied outer list changes.
copied[0].append(99)   # The shared inner list changes.

print(original)
# [[1, 2, 99], [3, 4]]

print(copied)
# [[1, 2, 99], [3, 4], [5, 6]]
```

Conceptually:

``` text
original ──> [ ──> [1, 2, 99], ──> [3, 4] ]
                 ↑
copied   ──> [ ──┘             ──┘, [5, 6] ]
```

### Deep Copy

A deep copy recursively copies objects contained within the original
object. The `copy` module provides `deepcopy()`.

``` python
import copy

original = [[1, 2], [3, 4]]
copied = copy.deepcopy(original)

copied[0].append(99)

print(original)
# [[1, 2], [3, 4]]

print(copied)
# [[1, 2, 99], [3, 4]]
```

A deep copy is useful when nested mutable data must be independent.

However, deep copying is not always appropriate. It can be expensive for
large structures, and some objects (for example, open files, sockets, or
objects with special external state) cannot be meaningfully deep-copied.
Custom classes can also define copying behavior.

### Shallow Copy vs. Deep Copy

  Feature                                Shallow copy                 Deep copy
  -------------------------------------- ---------------------------- -------------------
  Creates a new outer container          Yes                          Yes
  Recursively copies nested objects      No                           Generally yes
  Nested mutable objects may be shared   Yes                          Usually no
  Typical cost                           Lower                        Higher
  Tool                                   `copy.copy()` or `.copy()`   `copy.deepcopy()`

Choose the least complicated approach that gives the independence your
program needs.

## Tuples and Nested Mutability

A tuple is immutable: its element references cannot be reassigned after
the tuple is created. But an element can refer to a mutable object.

``` python
data = ([10, 20], "Python")

# This is allowed: the list inside the tuple is mutable.
data[0].append(30)

print(data)
# ([10, 20, 30], 'Python')

# This is not allowed: replacing a tuple element.
# data[0] = [1, 2, 3]  # TypeError
```

The tuple's structure remains fixed, but the list it refers to can
change.

This distinction is important: immutability is not automatically
recursive.

A related consequence is that a tuple containing a mutable, unhashable
object cannot be used as a dictionary key:

``` python
value = ([1, 2], 3)

# hash(value)  # TypeError: unhashable type: 'list'
```

A tuple is hashable only when all of its elements are hashable.

## Function Arguments and Mutability

Python passes object references to functions. A function parameter
becomes a local name referring to the supplied object.

If the supplied object is mutable, the function can mutate it:

``` python
def add_item(items):
    items.append("new")

values = ["old"]
add_item(values)

print(values)
# ['old', 'new']
```

Rebinding a parameter does not rebind the caller's variable:

``` python
def replace_items(items):
    items = ["replacement"]

values = ["original"]
replace_items(values)

print(values)
# ['original']
```

The parameter `items` was made to refer to a new list locally. The
caller's name `values` still refers to the original list.

If you do not want a function to mutate a caller's list, you can make a
copy inside the function:

``` python
def add_item_safely(items):
    result = items.copy()
    result.append("new")
    return result

values = ["old"]
updated = add_item_safely(values)

print(values)   # ['old']
print(updated)  # ['old', 'new']
```

Remember that `.copy()` is shallow. Use `copy.deepcopy()` when nested
mutable objects also need to be independent.

## Mutable Default Argument Pitfall

A common Python bug occurs when a mutable object is used as a default
argument.

### Incorrect pattern

``` python
def add_item(item, items=[]):
    items.append(item)
    return items

print(add_item("apple"))  # ['apple']
print(add_item("banana")) # ['apple', 'banana']
```

Why does this happen?

Default argument expressions are evaluated once when the function is
defined. The same list is reused for calls that omit the `items`
argument.

### Recommended pattern

Use `None` as the default and create a new list inside the function:

``` python
def add_item(item, items=None):
    if items is None:
        items = []

    items.append(item)
    return items

print(add_item("apple"))  # ['apple']
print(add_item("banana")) # ['banana']
```

This gives each call without an explicit `items` argument its own new
list.

## Common Mistakes and How to Avoid Them

### Mistake 1: Assuming assignment copies a list

``` python
a = [1, 2]
b = a
b.append(3)

print(a)  # [1, 2, 3]
```

**Avoid it:** Use `a.copy()` for a shallow copy or `copy.deepcopy(a)`
for a deep copy when needed.

### Mistake 2: Assuming a shallow copy duplicates nested lists

``` python
a = [[1, 2], [3, 4]]
b = a.copy()

b[0].append(5)
print(a)  # [[1, 2, 5], [3, 4]]
```

**Avoid it:** Understand the structure of your data. Use a deep copy if
nested mutable objects must not be shared.

### Mistake 3: Trying to change an immutable object in place

``` python
name = "Python"
# name[0] = "J"  # TypeError
```

**Avoid it:** Build a new value and reassign the variable.

### Mistake 4: Using `is` for value comparison

``` python
a = [1, 2]
b = [1, 2]

print(a is b)  # False
print(a == b)  # True
```

**Avoid it:** Use `==` for value equality and `is None` for a `None`
check.

### Mistake 5: Modifying a collection while iterating over it

``` python
numbers = [1, 2, 3, 4, 5]

for number in numbers:
    if number % 2 == 0:
        numbers.remove(number)
```

Changing a list during iteration can cause elements to be skipped or
produce confusing behavior.

**Avoid it:** Build a new list:

``` python
numbers = [1, 2, 3, 4, 5]
numbers = [number for number in numbers if number % 2 != 0]

print(numbers)  # [1, 3, 5]
```

### Mistake 6: Assuming an immutable container makes everything inside it immutable

``` python
record = ([1, 2], "active")
record[0].append(3)  # Allowed
```

**Avoid it:** Check the mutability of the objects stored inside
containers, not only the outer container.

## Best Practices

1.  **Know whether an object is mutable.** This helps you predict
    whether an operation changes shared state.
2.  **Use `==` for value comparisons.** Reserve `is` for identity
    checks, especially `is None`.
3.  **Do not confuse assignment with copying.** `b = a` creates another
    reference, not an independent object.
4.  **Choose the right copy depth.** Use a shallow copy when sharing
    nested objects is acceptable; use a deep copy when recursive
    independence is needed.
5.  **Avoid mutable default arguments.** Use `None` and initialize a
    fresh object inside the function.
6.  **Be deliberate when passing mutable objects to functions.**
    Document or avoid side effects when appropriate.
7.  **Prefer clear data flow.** Returning a new value can be easier to
    reason about than silently changing shared state.
8.  **Do not rely on object identity for numbers or strings.** Compare
    their values instead.
9.  **Remember that immutability is not automatically recursive.** A
    tuple can contain a list, for example.
10. **Test nested data structures.** Bugs involving shared inner objects
    can be difficult to notice.

## Quick Reference

  -----------------------------------------------------------------------
  Question                            Answer
  ----------------------------------- -----------------------------------
  Can a list be changed in place?     Yes; lists are mutable.

  Can a string character be replaced  No; strings are immutable.
  in place?                           

  Does `b = a` copy an object?        No; it binds another name to the
                                      same object.

  What does `==` test?                Value equality.

  What does `is` test?                Object identity.

  What does `list.copy()` make?       A shallow copy.

  What does `copy.deepcopy()` make?   A recursive deep copy, subject to
                                      object-specific behavior.

  Can a tuple contain a list?         Yes.

  Can that inner list be changed?     Yes.

  Why avoid `items=[]` as a default?  The same list is reused across
                                      calls.

  How can a function avoid mutating a Copy it before modifying it, then
  caller's flat list?                 return the copy.
  -----------------------------------------------------------------------

## Practice Exercises

Try to predict each output before running the code.

### Exercise 1: Shared reference

``` python
a = [1, 2, 3]
b = a
b[0] = 100

print(a)
print(b)
```

Questions: - What is printed? - Why do both names show the changed
value?

### Exercise 2: Equal values, different objects

``` python
a = [10, 20]
b = [10, 20]

print(a == b)
print(a is b)
```

Questions: - Which comparison is `True`? - Why?

### Exercise 3: Shallow copy

``` python
import copy

a = [[1, 2], [3, 4]]
b = copy.copy(a)

b[0].append(99)

print(a)
print(b)
```

Questions: - Does the original change? - Which objects are shared?

### Exercise 4: Deep copy

``` python
import copy

a = [[1, 2], [3, 4]]
b = copy.deepcopy(a)

b[0].append(99)

print(a)
print(b)
```

Question: - How is this result different from Exercise 3?

### Exercise 5: Tuple with a mutable object

``` python
data = ([1, 2], 3)
data[0].append(4)

print(data)
```

Questions: - Does this raise an error? - Why can the list change even
though the tuple is immutable?

### Exercise 6: Function mutation

``` python
def update(values):
    values.append(50)

numbers = [10, 20]
update(numbers)

print(numbers)
```

Question: - Why does the caller see the change?

### Exercise 7: Mutable default argument

``` python
def collect(value, values=[]):
    values.append(value)
    return values

print(collect("A"))
print(collect("B"))
```

Questions: - What is printed? - How would you fix the function?

## Exercise Answers

### Answer 1

``` text
[100, 2, 3]
[100, 2, 3]
```

Both names refer to the same list, so changing it through `b` is visible
through `a`.

### Answer 2

``` text
True
False
```

The lists have equal contents but are distinct objects.

### Answer 3

``` text
[[1, 2, 99], [3, 4]]
[[1, 2, 99], [3, 4]]
```

The outer list was copied, but the inner lists are shared. Mutating an
inner list is visible through both outer lists.

### Answer 4

``` text
[[1, 2], [3, 4]]
[[1, 2, 99], [3, 4]]
```

The deep copy has independent nested lists, so changing the copy does
not change the original.

### Answer 5

``` text
([1, 2, 4], 3)
```

The tuple's element references cannot be reassigned, but the list
referenced by the first element is mutable.

### Answer 6

``` text
[10, 20, 50]
```

The function parameter refers to the same list object as `numbers`. The
function mutates that shared object.

### Answer 7

``` text
['A']
['A', 'B']
```

The default list is created once and reused. A safe version is:

``` python
def collect(value, values=None):
    if values is None:
        values = []

    values.append(value)
    return values
```

## Summary

The most important ideas to remember are:

-   **Mutable objects** can be changed in place. Examples include lists,
    dictionaries, and sets.
-   **Immutable objects** cannot be changed in place. Examples include
    integers, strings, and tuples.
-   **Variables are names bound to objects.** Multiple names can refer
    to the same object.
-   **Aliasing** means multiple references point to one object.
-   **`==` compares values; `is` compares identity.**
-   **Assignment is not copying.** A shallow copy duplicates the outer
    container, while a deep copy recursively copies nested objects.
-   **An immutable container can hold mutable objects.** A tuple
    containing a list is a common example.
-   **Functions can mutate mutable arguments.** Rebinding a parameter is
    different from mutating the supplied object.
-   **Mutable default arguments can cause state to leak between function
    calls.** Prefer `None` as the default and create a new object inside
    the function.

A reliable way to master this topic is to predict what each example will
print, run it, and then explain the result in terms of objects,
references, mutation, and rebinding.

------------------------------------------------------------------------

**End of guide.**
