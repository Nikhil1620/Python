def Addition(A):
    Sum = 0
    for i in range(1,A+1):
        Sum = Sum + i

    return Sum

def main():
    No = int(input("enter the number : "))

    Result = Addition(No)

    print("The Addition is :",Result)
    
if __name__ == "__main__":
    main()
