#Annonated variables with expected types

student_name : str ="Naimul Islam"
score : float =92.08
is_passed : bool = True
Grade : str = "A+"


#Annotate function parameters and return value
def result(name : str, grade: str) -> str:   #here return type is string '->str'
     return f"Name is : {student_name} and Grade is {Grade}"

print(result(student_name,Grade))


