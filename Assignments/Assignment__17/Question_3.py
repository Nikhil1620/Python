
def Factorial(A):
    Ans = 1
    
    for i in range(1,A+1,1):
        Ans = Ans * i

    return Ans
        

def main():
    No = int(input('Enter a value: '))

    Result = Factorial(No)

    print("Factorial is :",Result)

if __name__ == "__main__":
    main()
