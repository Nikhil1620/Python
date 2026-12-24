from functools import reduce

Add = lambda Values: reduce(lambda No1, No2: No1 + No2, Values)

def main():

    Size = int(input("Enter number of elements: "))

    Data = []

    for i in range(Size):
        No = int(input("Enter a number: "))
        Data.append(No)

    Result = Add(Data)

    print("Addition:", Result)


if __name__ == "__main__":
    main()
