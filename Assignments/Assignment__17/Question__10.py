

def SumDigits(A):
    Sum = 0
    
    while A != 0:
        B = A % 10
        A = A // 10
        Sum = Sum + B

    return Sum

def main():
    No = int(input('Enter a value: '))

    Result = SumDigits(No)

    print("The Sum of digits are : ", Result)
    

if __name__ == "__main__":
    main()
