def PrimeSum(Values):
    Sum = 0
    
    for i in range(len(Values)):
        if Values[i] > 1:
            for j in range(2, Values[i]):
                if Values[i] % j == 0:
                    break
            else:
                Sum = Sum + Values[i]

    return Sum

def main():
    Data = []
    
    Size = int(input('Enter a number of elemets : '))

    for i in range(Size):
        No = int(input('Enter a value: '))
        Data.append(No)

    Result = PrimeSum(Data)

    print("The addition of the prime numbers in the list is :", Result)
if __name__ == "__main__":
    main()
