#Modern Python lets you write built-in collection types directly, 
# such as list[str] and dict[str, int]. This syntax is concise and easy to read.

def average_score(scores : list[int]) -> float:

    return sum(scores)/len(scores)

marks = [87,73,90,67,85]

print(average_score(marks))

