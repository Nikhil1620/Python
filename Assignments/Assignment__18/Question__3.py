
def Minium(Values):
    Min = Values[0]

    for i in range(0,len(Values)):
        if Min > Values[i]:
            Min = Values[i]
        else:
            pass

    return Min

def main():
    Data = []
    
    Size = int(input('Enter the Size : '))

    for i in range(0,Size):
        No = int(input('Enter a value: '))
        Data.append(No)

    Result = Minium(Data)

    print("Minimum is :", Result)

if __name__ == "__main__":
    main()
