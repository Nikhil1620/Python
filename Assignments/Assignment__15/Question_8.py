CheckDivisible = lambda Values: list(filter(lambda No: No % 3 == 0 and No % 5 == 0, Values))

def main():

    Size = int(input("Enter number of elements: "))

    Data = []

    for i in range(Size):
        No = int(input("Enter a number: "))
        Data.append(No)

    Result = CheckDivisible(Data)

    print("Numbers divisible by 3 and 5:", Result)


if __name__ == "__main__":
    main()
