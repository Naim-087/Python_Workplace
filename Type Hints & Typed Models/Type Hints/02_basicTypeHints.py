
student_name : str ="Naimul Islam"
Score : float =92.08
is_passed : bool = True
Grade : str = "A+"


#Annotate function parameters and return value
def result(name : str,  passed : bool ,grade: str , score:float) -> str:   #here return type is string '->str'
     return f"Name is : {student_name} | Passed : {is_passed} | Grade: {Grade} | Score : {score}"

print(result(student_name,is_passed,Grade,Score))

