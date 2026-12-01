# Python References & Object Identity

A concise guide to understanding how Python variables refer to objects,
how object identity works, and how to avoid common reference-related
bugs.

------------------------------------------------------------------------

## Table of Contents

-   [1. What Is a Reference?](#1-what-is-a-reference)
-   [2. Variables and Objects](#2-variables-and-objects)
-   [3. Object Identity](#3-object-identity)
-   [4. `==` vs `is`](#4--vs-is)
-   [5. Aliasing](#5-aliasing)
-   [6. Copying Objects](#6-copying-objects)
-   [7. Common Mistakes](#7-common-mistakes)
-   [8. Best Practices](#8-best-practices)
-   [9. Quick Summary](#9-quick-summary)
-   [10. Practice](#10-practice)

------------------------------------------------------------------------

## 1. What Is a Reference?

In Python, a variable is a **name bound to an object**. It is helpful to
think of a variable as a label that refers to an object, rather than a
box that permanently stores a value.

``` python
name = "Python"
numbers = [10, 20, 30]
```

Here:

-   `name` refers to a string object.
-   `numbers` refers to a list object.

The object exists independently of the variable name used to access it.

## 2. Variables and Objects

Assigning one variable to another does not automatically create a copy.
Both names can refer to the same object.

``` python
a = [1, 2, 3]
b = a

b.append(4)

print(a)  # [1, 2, 3, 4]
print(b)  # [1, 2, 3, 4]
```

**Why?** `a` and `b` refer to the same list. The list was changed
through `b`, so the change is also visible through `a`.

``` text
a ──┐
    ├──> [1, 2, 3, 4]
b ──┘
```

## 3. Object Identity

Object identity tells you whether two references point to the **same
object**.

Python provides the built-in `id()` function to obtain an object's
identity value.

``` python
a = [10, 20]
b = a

print(id(a))
print(id(b))
print(id(a) == id(b))  # True
```

Because `a` and `b` refer to the same object, their identity values are
equal.

> The value returned by `id()` is guaranteed to be unique and constant
> for an object's lifetime. Its exact representation is
> implementation-dependent; do not treat it as a portable memory
> address.

## 4. `==` vs `is`

These operators answer different questions:

  Operator   Meaning    Checks
  ---------- ---------- ---------------------------------------------
  `==`       Equality   Whether values compare equal
  `is`       Identity   Whether references point to the same object

### Example

``` python
a = [1, 2, 3]
b = [1, 2, 3]
c = a

print(a == b)  # True
print(a is b)  # False

print(a == c)  # True
print(a is c)  # True
```

-   `a == b` is `True` because the lists have equal contents.
-   `a is b` is `False` because they are separate list objects.
-   `a is c` is `True` because both names refer to one object.

**Best practice:** Use `==` for normal value comparisons. Use `is` when
identity matters, especially for checking `None`:

``` python
result = None

if result is None:
    print("No result available")
```

Do not use `is` to compare strings or numbers by value.

## 5. Aliasing

**Aliasing** happens when multiple variable names refer to the same
object.

``` python
user = {"name": "Sam", "skills": ["Python"]}
another_name = user

another_name["skills"].append("SQL")

print(user)
# {'name': 'Sam', 'skills': ['Python', 'SQL']}
```

The dictionary is shared, and its nested list is shared too.

Aliasing can be useful, but unexpected mutation through one reference
can affect code using another reference.

## 6. Copying Objects

If you need an independent object, you may need to copy it.

### Assignment: no copy

``` python
a = [1, 2, 3]
b = a

print(a is b)  # True
```

### Shallow copy

A shallow copy creates a new outer object but keeps references to nested
objects.

``` python
a = [[1, 2], [3, 4]]
b = a.copy()

b.append([5, 6])
b[0].append(99)

print(a)  # [[1, 2, 99], [3, 4]]
print(b)  # [[1, 2, 99], [3, 4], [5, 6]]
```

The outer lists are different, but the inner lists are shared.

### Deep copy

A deep copy recursively copies nested objects in typical data
structures.

``` python
import copy

a = [[1, 2], [3, 4]]
b = copy.deepcopy(a)

b[0].append(99)

print(a)  # [[1, 2], [3, 4]]
print(b)  # [[1, 2, 99], [3, 4]]
```

### Quick comparison

  Operation              New outer object?   Nested mutable objects shared?
  -------------------- ------------------- --------------------------------
  `b = a`                               No                              Yes
  `a.copy()`                           Yes                              Yes
  `copy.deepcopy(a)`                   Yes                     Generally no

Deep copying has limitations for some objects and may be more expensive.
Choose it only when independent nested data is needed.

## 7. Common Mistakes

### Mistake 1: Thinking assignment creates a copy

``` python
first = [1, 2]
second = first
second.append(3)

print(first)  # [1, 2, 3]
```

**Fix:** Use `.copy()` or `copy.deepcopy()` when an independent copy is
required.

### Mistake 2: Using `is` for value comparison

``` python
a = [1, 2]
b = [1, 2]

print(a is b)  # False
print(a == b)  # True
```

**Fix:** Use `==` to compare values.

### Mistake 3: Assuming a shallow copy separates nested objects

``` python
original = [[1, 2]]
copied = original.copy()

copied[0].append(3)

print(original)  # [[1, 2, 3]]
```

**Fix:** Use `copy.deepcopy()` if nested mutable objects must be
independent.

## 8. Best Practices

-   Remember that variables are names bound to objects.
-   Do not confuse assignment with copying.
-   Use `==` for value equality and `is` for identity.
-   Use `is None` when checking for `None`.
-   Be aware when multiple parts of your program share a mutable object.
-   Choose shallow or deep copying based on the structure of your data.
-   Avoid relying on `id()` values as memory addresses.

## 9. Quick Summary

  Concept        Remember
  -------------- ---------------------------------------------------
  Reference      A variable name refers to an object
  Assignment     Binds another name; does not copy
  `id(obj)`      Returns an object's identity value
  `==`           Compares values
  `is`           Checks object identity
  Aliasing       Multiple names refer to one object
  Shallow copy   New outer object; nested references are shared
  Deep copy      Recursively copies nested objects where supported

## 10. Practice

Predict the output before running this code:

``` python
a = [10, 20, 30]
b = a
c = a.copy()

b.append(40)
c.append(50)

print(a)
print(b)
print(c)

print(a is b)
print(a is c)
print(a == c)
```

```{=html}
<details>
```
```{=html}
<summary>
```
`<strong>`{=html}Show answer`</strong>`{=html}
```{=html}
</summary>
```
``` text
[10, 20, 30, 40]
[10, 20, 30, 40]
[10, 20, 30, 50]
True
False
False
```

`a` and `b` share one list. `c` is a separate shallow copy, so appending
to it does not change the original list.

```{=html}
</details>
```

------------------------------------------------------------------------

**Next step:** Practice explaining the difference between a reference,
an object, and an object's identity in your own words.
