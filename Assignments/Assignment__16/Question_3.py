def Addition(A,B):
    Ans = 0
    Ans = A+B

    return Ans
      
def main():

    No1 = int(input("Enter a value 1: "))
    No2 = int(input("Enter a value 2: "))

    Result = Addition(No1, No2)

    print("Addition is :",Result)
if __name__ == "__main__":
    main()
