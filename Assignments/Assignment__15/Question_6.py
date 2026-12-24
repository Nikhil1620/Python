from functools import reduce

Minimum = lambda Values: reduce(lambda No1, No2: No1 if No1 < No2 else No2, Values)

def main():

    Size = int(input("Enter number of elements: "))

    Data = []

    for i in range(Size):
        No = int(input("Enter a number: "))
        Data.append(No)

    Result = Minimum(Data)

    print("Minimum element:", Result)


if __name__ == "__main__":
    main()
