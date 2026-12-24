from functools import reduce

Maximum = lambda Values: reduce(lambda No1, No2: No1 if No1 > No2 else No2, Values)

def main():

    Size = int(input("Enter number of elements: "))

    data = []

    for i in range(Size):
        No = int(input("Enter a number: "))
        Data.append(No)

    Result = Maximum(Data)

    print("Maximum element:", Result)


if __name__ == "__main__":
    main()
