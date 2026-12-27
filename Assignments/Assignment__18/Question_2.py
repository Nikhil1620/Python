
def Maximum(Values):
    Max = 0

    for i in Values:
        if Max < i:
            Max = i
        else:
            pass

    return Max

def main():
    Data = []
    
    Size = int(input('Enter the Size : '))

    for i in range(0,Size):
        No = int(input('Enter a value: '))
        Data.append(No)

    Result = Maximum(Data)

    print("Maximum is :", Result)

if __name__ == "__main__":
    main()
