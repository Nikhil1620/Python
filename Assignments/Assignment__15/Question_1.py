Square = lambda Values: list(map(lambda No: No * No, Values))

def main():

    Size = int(input("Enter number of elements: "))

    Data = []

    for i in range(Size):
        No = int(input("Enter a number: "))
        Data.append(No)

    Result = Square(Data)

    print("Squares:", Result)


if __name__ == "__main__":
    main()
