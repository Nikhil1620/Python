def CheckPrime(A):
    if (A % 1) == 0 and (A % A) == 0 and (A % 2) == 1 and (A % 3) == 1:
        return True
    else:
        return False

def main():
    No = int(input('Enter a value : '))

    Result = CheckPrime(No)

    if Result == True:
        print("Prime Number")
    else:
        print("Not Prime Number")
    
if __name__ == "__main__":
    main()
