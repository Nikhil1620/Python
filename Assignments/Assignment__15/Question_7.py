CheckLength = lambda Values: list(filter(lambda Name: len(Name) > 5, Values))

def main():

    Size = int(input("Enter number of elements: "))

    Data = []

    for i in range(Size):
        Name = input("Enter a string: ")
        Data.append(Name)

    Result = CheckLength(Data)

    print("Strings having length greater than 5:", Result)


if __name__ == "__main__":
    main()
