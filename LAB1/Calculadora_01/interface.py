from main import calculator

flag = True
print("OPERATOR SYMBOLS:\naddition: +\nsubtraction: -\nmultiplication: *\ndivision: /\nsquare root: sqrt\n"
    "Insert the calculation using the format 'var1 operator var2'\nTo exit use ext")
while flag:
    calculation = str(input("\n> ")).split()
    if calculation[0] == "ext":
        flag = False
    elif calculation[1] == "sqrt":
        print(calculator(int(calculation[0]), calculation[1], None))
    else:
        print(calculator(int(calculation[0]), calculation[1], int(calculation[2])))


