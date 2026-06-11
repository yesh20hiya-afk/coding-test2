def add(a,b):
  return(a + b)
    
def sub(a,b):
    return(a-b)
 
def mul(a,b):
   return(a*b)
    
def div(a,b):
    return(a/b)

x = input("enter a type of thing you are using: ")


a = int (input("enter an integer: "))


b = int (input("enter an integer 2: "))


if x == "addition":
    print(add(a,b))
    
elif x == "subtraction":
    print(sub(a,b))

elif x == "multiplication":
    print(mul(a,b))

elif x == "division":
    print(div(a,b))



