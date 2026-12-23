def DivisionTest(A):
    if A % 3 == 0 and A % 5 == 0:
        return True
    else:
        return False

def main():
    No = int(input('Enter a value : '))

    Result = DivisionTest(No)

    if Result == True:
        print(No,"is divisible by 3 and 5")
    else:
        print(No,"is not divisible by 3 and 5")

if __name__ == "__main__":
    main()
