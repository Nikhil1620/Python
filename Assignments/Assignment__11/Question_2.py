
def CountDigits(A):
    Count = 0

    while A != 0:
        A = A // 10
        Count = Count+1
        
    return Count
    
def main():
    No = int(input('Enter a value : '))

    Result = CountDigits(No)

    print("The number of digits are : ",Result)
    
if __name__ == "__main__":
    main()
