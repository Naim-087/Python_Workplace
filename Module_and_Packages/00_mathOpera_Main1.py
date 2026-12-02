
import importlib

mathOpera_Mod1 = importlib.import_module("00_mathOpera_Mod1")

result1 = mathOpera_Mod1.add(10,20)

result2 = mathOpera_Mod1.multiply(25,46)

result3 = mathOpera_Mod1.multiply(24,3)


Result = [result1,result2,result3]

for r in Result:
    print(r)