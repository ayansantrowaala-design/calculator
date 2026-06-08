Num1=int(input("Enter a no : "))
operator = input("Enter an operator (+, -, *, /): ")
Num2=int(input("Enter a no :  "))



if(operator=="+"):
    print(Num1+Num2)
elif(operator=="-"):
    print(Num1-Num2)    
elif(operator=="*"):
    print(Num1*Num2)    
elif(operator=="/"):
    if(Num2==0):
        print("This is not a valid no")
    else:
        print(Num1/Num2)    
else:
    print("Invalid no")            