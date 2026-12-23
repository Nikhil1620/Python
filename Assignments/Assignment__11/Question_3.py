def Summation(A):
    Sum = 0
    while A != 0:
        B = A % 10 
        Sum = Sum + B
        A = A // 10

    return Sum
    
def main():
    No = int(input("Enter the number : "))

    Result = Summation(No)

    print("The summation of the digits from the given number is :",Result)
    

if __name__ == "__main__":
    main()
