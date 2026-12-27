
def Addition(Values):
    Sum = 0

    for i in Values:
        Sum = Sum + i

    return Sum

def main():
    Data = []
    
    Size = int(input('Enter the Size : '))

    for i in range(0,Size):
        No = int(input('Enter a value: '))
        Data.append(No)

    Result = Addition(Data)

    print("Addition of the numbers in the list is :", Result)

if __name__ == "__main__":
    main()
