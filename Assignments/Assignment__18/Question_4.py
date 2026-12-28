def Search(Values, A):
    Count = 0
    
    for i in range(len(Values)):
        if A == Values[i]:
            Count = Count + 1

    return Count

def main():
    Data = []
    
    Size = int(input('Enter a number of elemets : '))

    for i in range(Size):
        No = int(input('Enter a value: '))
        Data.append(No)

    Num = int(input('Enter a number you want to count : '))

    Result = Search(Data,Num)

    print(Result)

if __name__ == "__main__":
    main()
