def Addition(A,B):
    Ans = 0
    Ans = A+B
    return Ans

def Substarction(A,B):
    Ans = 0
    Ans = A-B
    return Ans

def Multiplication(A,B):
    Ans = 0
    Ans = A*B
    return Ans

def Division(A,B):
    Ans = 0
    Ans = A / B
    return Ans
        

def main():
    No1 = int(input("Enter the number 1 : "))
    No2 = int(input("Enter the number 2: "))

    print("The Addition is : ",Addition(No1,No2))
          
    print("The Substraction is : ",Substarction(No1,No2))
          
    print("The Multiplication is : ",Multiplication(No1,No2))
          
    print("The Division is : ",Division(No1,No2))
    
if __name__ == "__main__":
    main()
