def Factorial(A):
    Ans = 1
    for i in range(A,0,-1):
        Ans = Ans * i
    return Ans

def main():
    No = int(input("enter the number : "))

    Result = Factorial(No)

    print("The Factorial is :",Result)
    
if __name__ == "__main__":
    main()
