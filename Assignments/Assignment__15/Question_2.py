Even = lambda Values: list(filter(lambda No: No % 2 == 0, Values))

def main():

    Size = int(input("Enter number of elements: "))

    Data = []

    for i in range(Size):
        No = int(input("Enter a number: "))
        Data.append(No)

    Result = Even(Data)

    print("Even numbers:", Result)


if __name__ == "__main__":
    main()
