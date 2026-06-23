#SIMPLE CALCULATOR
#ADDITION FUNCTION
def add(x,y):
    return x+y
#SUBRACTION FUNCTION
def sub(x,y):
    return x-y
#MULTIPLICATION FUNCTION
def mult(x,y):
    return x*y
#DIVISION FUNCTION
def div(x,y):
    if y == 0:
        return "Cannot divide by zero"
    return x/y

x=float(input("CHOOSE FIRST NUMBER:"))
y=float(input("CHOOSE SECOND NUMBER:"))
func = input("CHOOSE WHETHER TO ADD/SUBRACT/MULTIPLY/DIVIDE :").upper()
if func=="ADD":
    output=add(x,y)
    print(output)
elif func=="SUBRACT":
    output=sub(x,y)
    print(output)
elif func=="MULTIPLY":
    output=mult(x,y)
    print(output)
elif func=="DIVIDE":
    output= div(x,y)
    print(output)
else:
    print("INPUT IS INVALID")
    
    
