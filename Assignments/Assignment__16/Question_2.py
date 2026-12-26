def CheckEven(A):

    if A % 2 == 0:
        return True
    else:
        return False
      
def main():

    No = int(input("Enter a value: "))

    Result = CheckEven(No)

    if Result == True:
        print("Even number")
    else:
        print("Odd Numner")
    
if __name__ == "__main__":
    main()
